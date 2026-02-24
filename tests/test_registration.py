import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators
from helpers import generate_unique_email

@allure.epic("Регистрация пользователя")
@allure.feature("Форма регистрации")

class TestRegistration:

    @allure.title("Параметризованный тест регистрации")
    @allure.description("Проверка сценариев регистрации с валидными и невалидными паролями")
    @pytest.mark.parametrize(
        "name, password, expected_success, expected_error_text",
        [
            # Валидные данные (успешная регистрация)
            ("Никита", "123456", True, None),
            # Невалидные пароли (менее 6 символов)
            ("Никита", "12345", False, "Некорректный пароль"),
            ("Никита", "123", False, "Некорректный пароль"),
        ]
    )
    def test_registration_parametrized(
        self,
        driver,
        go_to_register_page,
        wait,
        name,
        password,
        expected_success,
        expected_error_text
    ):
        # Генерируем уникальный email для теста
        email = generate_unique_email()

        with allure.step(f"Открыть страницу регистрации и заполнить форму: имя={name}, email={email}, пароль={password}"):
            go_to_register_page()
            driver.find_element(*AuthLocators.REGISTER_NAME).send_keys(name)
            driver.find_element(*AuthLocators.REGISTER_EMAIL).send_keys(email)
            driver.find_element(*AuthLocators.REGISTER_PASSWORD).send_keys(password)

        with allure.step("Нажать кнопку «Зарегистрироваться»"):
            driver.find_element(*AuthLocators.REGISTER_BUTTON).click()

        if expected_success:
            with allure.step("Проверить успешную регистрацию (редирект на страницу входа)"):
                login_button = wait.until(
                    EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON)
                )
                assert login_button.is_displayed(), "Кнопка входа не появилась"
                assert "login" in driver.current_url, "URL не содержит /login"
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="success_login_page",
                    attachment_type=allure.attachment_type.PNG
                )
        else:
            with allure.step(f"Проверить появление ошибки: ожидается '{expected_error_text}'"):
                error_element = wait.until(
                    EC.visibility_of_element_located(AuthLocators.ERROR_MESSAGE)
                )
                error_text = error_element.text
                allure.attach(
                    error_text,
                    name="error_message_text",
                    attachment_type=allure.attachment_type.TEXT
                )
                assert expected_error_text in error_text, \
                    f"Ожидалась ошибка '{expected_error_text}', получена '{error_text}'"

    @allure.title("Регистрация с пустым паролем")
    def test_registration_empty_password(self, driver, go_to_register_page, wait):
        email = generate_unique_email()

        with allure.step("Открыть страницу регистрации и заполнить только имя и email"):
            go_to_register_page()
            driver.find_element(*AuthLocators.REGISTER_NAME).send_keys("Никита")
            driver.find_element(*AuthLocators.REGISTER_EMAIL).send_keys(email)

        register_button = driver.find_element(*AuthLocators.REGISTER_BUTTON)

        if register_button.is_enabled():
            with allure.step("Кнопка активна — кликаем и ждём ошибку"):
                register_button.click()
                error = wait.until(EC.visibility_of_element_located(AuthLocators.ERROR_MESSAGE))
                assert "обязательно" in error.text or "некорректный" in error.text
        else:
            with allure.step("Кнопка неактивна — проверка пройдена"):
                assert not register_button.is_enabled()
