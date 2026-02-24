import allure
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, AuthLocators, PersonalAccountLocators

@allure.epic("Личный кабинет")
@allure.feature("Переход в личный кабинет")
class TestPersonalAccountNavigation:

    @allure.title("Переход в личный кабинет для неавторизованного пользователя")
    @allure.description("Проверка, что клик по 'Личный кабинет' ведёт на страницу входа")
    def test_go_to_personal_account_unauthorized(self, driver, wait):
        with allure.step("Открыть главную страницу"):
            driver.get("https://stellarburgers.education-services.ru/")

        with allure.step("Кликнуть по ссылке «Личный кабинет» в шапке"):
            personal_account_link = wait.until(
                EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_LINK)
            )
            personal_account_link.click()

        with allure.step("Проверить, что произошёл переход на страницу входа (URL содержит /login)"):
            wait.until(EC.url_contains("/login"))
            allure.attach(driver.current_url, name="URL после клика", attachment_type=allure.attachment_type.TEXT)
            assert "login" in driver.current_url, "URL не содержит /login"

    @allure.title("Переход в личный кабинет для авторизованного пользователя")
    def test_go_to_personal_account_authorized(self, driver, logged_in_user, wait):
        with allure.step("Открыть главную страницу (пользователь уже авторизован)"):
            driver.get("https://stellarburgers.education-services.ru/")

        with allure.step("Кликнуть по ссылке «Личный кабинет» в шапке сайта"):
            personal_account_link = wait.until(
                EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_LINK)
            )
            personal_account_link.click()

        with allure.step("Проверить, что произошёл переход на страницу профиля (отображается поле Имя)"):
            profile_name = wait.until(
                EC.visibility_of_element_located(PersonalAccountLocators.PROFILE_NAME)
            )
            allure.attach(driver.current_url, name="URL после клика", attachment_type=allure.attachment_type.TEXT)
            assert profile_name.is_displayed(), "Поле Имя не отображается – страница профиля не загрузилась"