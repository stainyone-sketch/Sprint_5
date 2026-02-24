import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, MainPageLocators

@allure.epic("Авторизация пользователя")
@allure.feature("Вход в систему")
class TestLogin:

    @allure.title("Вход через главную страницу (кнопка «Войти в аккаунт»)")
    def test_login_via_main_button(self, driver, registered_user, wait):
        user_data = registered_user

        with allure.step("Перейти на главную страницу"):
            driver.get("https://stellarburgers.education-services.ru/")

        with allure.step("Нажать кнопку «Войти в аккаунт»"):
            main_login_button = wait.until(
                EC.element_to_be_clickable(MainPageLocators.LOGIN_ACCOUNT_BUTTON)
            )
            main_login_button.click()

        with allure.step("Дождаться загрузки страницы входа (URL содержит /login)"):
            wait.until(EC.url_contains("/login"))
            allure.attach(driver.current_url, name="URL после клика", attachment_type=allure.attachment_type.TEXT)

        with allure.step("Заполнить форму входа данными зарегистрированного пользователя"):
            email_field = wait.until(
                EC.visibility_of_element_located(AuthLocators.LOGIN_EMAIL)
            )
            email_field.send_keys(user_data["email"])

            password_field = driver.find_element(*AuthLocators.LOGIN_PASSWORD)
            password_field.send_keys(user_data["password"])

            driver.find_element(*AuthLocators.LOGIN_BUTTON).click()

        with allure.step("Проверить успешный вход (появилась кнопка «Оформить заказ»)"):
            order_button = wait.until(
                EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']"))
            )
            assert order_button.is_displayed(), "Кнопка 'Оформить заказ' не появилась — вход не выполнен"

    @allure.title("Вход через кнопку «Личный кабинет» на главной")
    def test_login_via_personal_account(self, driver, registered_user, wait):
        user_data = registered_user

        with allure.step("Перейти на главную страницу"):
            driver.get("https://stellarburgers.education-services.ru/")

        with allure.step("Нажать «Личный кабинет» в шапке"):
            personal_account_link = wait.until(
                EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_LINK)
            )
            personal_account_link.click()

        with allure.step("Дождаться загрузки страницы входа (URL содержит /login)"):
            wait.until(EC.url_contains("/login"))
            allure.attach(driver.current_url, name="URL после клика", attachment_type=allure.attachment_type.TEXT)

        with allure.step("Заполнить форму входа"):
            email_field = wait.until(
                EC.visibility_of_element_located(AuthLocators.LOGIN_EMAIL)
            )
            email_field.send_keys(user_data["email"])

            password_field = driver.find_element(*AuthLocators.LOGIN_PASSWORD)
            password_field.send_keys(user_data["password"])

            driver.find_element(*AuthLocators.LOGIN_BUTTON).click()

        with allure.step("Проверить успешный вход"):
            order_button = wait.until(
                EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']"))
            )
            assert order_button.is_displayed()

    @allure.title("Вход через кнопку в форме регистрации")
    def test_login_via_register_form(self, driver, registered_user, wait):
        user_data = registered_user

        with allure.step("Перейти на страницу регистрации"):
            driver.get("https://stellarburgers.education-services.ru/register")

        with allure.step("Нажать ссылку «Войти» (на странице регистрации)"):
            login_link = wait.until(
                EC.element_to_be_clickable(AuthLocators.LOGIN_LINK)
            )
            login_link.click()

        with allure.step("Дождаться загрузки страницы входа (URL содержит /login)"):
            wait.until(EC.url_contains("/login"))
            allure.attach(driver.current_url, name="URL после клика", attachment_type=allure.attachment_type.TEXT)

        with allure.step("Заполнить форму входа"):
            email_field = wait.until(
                EC.visibility_of_element_located(AuthLocators.LOGIN_EMAIL)
            )
            email_field.send_keys(user_data["email"])

            password_field = driver.find_element(*AuthLocators.LOGIN_PASSWORD)
            password_field.send_keys(user_data["password"])

            driver.find_element(*AuthLocators.LOGIN_BUTTON).click()

        with allure.step("Проверить успешный вход"):
            order_button = wait.until(
                EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']"))
            )
            assert order_button.is_displayed()

    @allure.title("Вход через форму восстановления пароля")
    def test_login_via_forgot_password_form(self, driver, registered_user, wait):
        user_data = registered_user

        with allure.step("Перейти на страницу восстановления пароля"):
            driver.get("https://stellarburgers.education-services.ru/forgot-password")

        with allure.step("Нажать ссылку «Войти» (на странице восстановления)"):
            login_link = wait.until(
                EC.element_to_be_clickable(AuthLocators.LOGIN_LINK)
            )
            login_link.click()

        with allure.step("Дождаться загрузки страницы входа (URL содержит /login)"):
            wait.until(EC.url_contains("/login"))
            allure.attach(driver.current_url, name="URL после клика", attachment_type=allure.attachment_type.TEXT)

        with allure.step("Заполнить форму входа"):
            email_field = wait.until(
                EC.visibility_of_element_located(AuthLocators.LOGIN_EMAIL)
            )
            email_field.send_keys(user_data["email"])

            password_field = driver.find_element(*AuthLocators.LOGIN_PASSWORD)
            password_field.send_keys(user_data["password"])

            driver.find_element(*AuthLocators.LOGIN_BUTTON).click()

        with allure.step("Проверить успешный вход"):
            order_button = wait.until(
                EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']"))
            )
            assert order_button.is_displayed()
            