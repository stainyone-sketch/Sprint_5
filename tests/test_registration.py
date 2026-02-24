import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators
from helpers import generate_unique_email
from data import TestData


@allure.epic("Регистрация пользователя")
@allure.feature("Форма регистрации")
class TestRegistration:

    @allure.title("Успешная регистрация с валидными данными")
    @allure.description("Проверка, что при вводе корректных данных происходит переход на страницу входа")
    def test_registration_success(self, driver, go_to_register_page, wait):
        email = generate_unique_email(domain="yandex.ru")

        with allure.step("Открыть страницу регистрации и заполнить форму валидными данными"):
            go_to_register_page()
            driver.find_element(*AuthLocators.REGISTER_NAME).send_keys(TestData.USER_NAME)
            driver.find_element(*AuthLocators.REGISTER_EMAIL).send_keys(email)
            driver.find_element(*AuthLocators.REGISTER_PASSWORD).send_keys(TestData.USER_PASSWORD)

        with allure.step("Нажать кнопку «Зарегистрироваться»"):
            driver.find_element(*AuthLocators.REGISTER_BUTTON).click()

        with allure.step("Проверить переход на страницу входа (появление кнопки «Войти»)"):
            login_button = wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON))
            assert login_button.is_displayed(), "Кнопка входа не появилась"
            assert "login" in driver.current_url, "URL не содержит /login"
            allure.attach(driver.get_screenshot_as_png(), name="success_login_page", attachment_type=allure.attachment_type.PNG)

    @allure.title("Регистрация с невалидным паролем")
    @allure.description("Проверка появления ошибки при вводе пароля менее 6 символов")
    @pytest.mark.parametrize(
        "invalid_password",
        [
            TestData.USER_INVALID_PASSWORD,
            TestData.USER_PASSWORD_TOO_SHORT,
        ]
    )
    def test_registration_invalid_password(self, driver, go_to_register_page, wait, invalid_password):
        email = generate_unique_email()

        with allure.step(f"Открыть страницу регистрации и заполнить форму с паролем '{invalid_password}'"):
            go_to_register_page()
            driver.find_element(*AuthLocators.REGISTER_NAME).send_keys(TestData.USER_NAME)
            driver.find_element(*AuthLocators.REGISTER_EMAIL).send_keys(email)
            driver.find_element(*AuthLocators.REGISTER_PASSWORD).send_keys(invalid_password)

        with allure.step("Нажать кнопку «Зарегистрироваться»"):
            driver.find_element(*AuthLocators.REGISTER_BUTTON).click()

        with allure.step("Проверить появление сообщения об ошибке"):
            error_element = wait.until(EC.visibility_of_element_located(AuthLocators.ERROR_MESSAGE))
            error_text = error_element.text
            allure.attach(error_text, name="error_message_text", attachment_type=allure.attachment_type.TEXT)
            assert TestData.ERROR_INVALID_PASSWORD in error_text, \
                f"Ожидалась ошибка '{TestData.ERROR_INVALID_PASSWORD}', получена '{error_text}'"

    @allure.title("Регистрация с пустым паролем – кнопка неактивна")
    @allure.description("Проверка, что при пустом пароле кнопка «Зарегистрироваться» неактивна")
    def test_registration_empty_password_button_disabled(self, driver, go_to_register_page, wait):
        email = generate_unique_email()

        with allure.step("Открыть страницу регистрации и заполнить только имя и email"):
            go_to_register_page()
            driver.find_element(*AuthLocators.REGISTER_NAME).send_keys(TestData.USER_NAME)
            driver.find_element(*AuthLocators.REGISTER_EMAIL).send_keys(email)
            # Пароль не заполняем

        with allure.step("Проверить, что кнопка «Зарегистрироваться» неактивна"):
            register_button = driver.find_element(*AuthLocators.REGISTER_BUTTON)
            assert not register_button.is_enabled(), "Кнопка должна быть неактивна при пустом пароле"