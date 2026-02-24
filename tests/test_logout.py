import allure
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, MainPageLocators, PersonalAccountLocators


@allure.epic("Выход из аккаунта")
@allure.feature("Кнопка «Выйти» в личном кабинете")
class TestLogout:

    @allure.title("Выход из аккаунта по кнопке «Выйти» в личном кабинете")
    def test_logout_from_personal_account(self, driver, logged_in_user, wait):
        with allure.step("Перейти в личный кабинет"):
            personal_account_link = wait.until(
                EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_LINK)
            )
            personal_account_link.click()

        with allure.step("Подтвердить, что открылась страница профиля (поле Имя)"):
            wait.until(EC.visibility_of_element_located(PersonalAccountLocators.PROFILE_NAME))

        with allure.step("Нажать кнопку «Выйти»"):
            logout_button = wait.until(
                EC.element_to_be_clickable(PersonalAccountLocators.LOGOUT_BUTTON)
            )
            logout_button.click()

        with allure.step("Проверить, что произошёл выход из аккаунта (появилась страница входа)"):
            # Ожидаем редирект на страницу логина
            wait.until(EC.url_contains("/login"))
            allure.attach(driver.current_url, name="URL после выхода", attachment_type=allure.attachment_type.TEXT)
            
            # Проверяем наличие поля Email на странице входа
            email_field = wait.until(
                EC.visibility_of_element_located(AuthLocators.LOGIN_EMAIL)
            )
            assert email_field.is_displayed(), "Поле Email не появилось – выход не выполнен"
            