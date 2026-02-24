import allure
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, PersonalAccountLocators


@allure.epic("Навигация")
@allure.feature("Переход из личного кабинета в конструктор")
class TestNavigationFromPersonalAccount:

    @allure.title("Переход по клику на «Конструктор» из личного кабинета")
    def test_go_to_constructor_via_constructor_link(self, driver, logged_in_user, wait):
        with allure.step("Кликнуть по ссылке «Личный кабинет»"):
            personal_account_link = wait.until(
                EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_LINK)
            )
            personal_account_link.click()

        with allure.step("Подтвердить, что открылась страница профиля"):
            wait.until(EC.visibility_of_element_located(PersonalAccountLocators.PROFILE_NAME))

        with allure.step("Кликнуть по ссылке «Конструктор» в шапке"):
            constructor_link = wait.until(
                EC.element_to_be_clickable(MainPageLocators.CONSTRUCTOR_LINK)
            )
            constructor_link.click()

        with allure.step("Проверить, что открылась главная страница конструктора"):
            header = wait.until(
                EC.visibility_of_element_located(MainPageLocators.MAIN_HEADER)
            )
            assert header.is_displayed(), "Заголовок 'Соберите бургер' не появился — переход не выполнен"
            allure.attach(driver.current_url, name="URL после клика", attachment_type=allure.attachment_type.TEXT)

    @allure.title("Переход по клику на логотип Stellar Burgers из личного кабинета")
    def test_go_to_constructor_via_logo(self, driver, logged_in_user, wait):
        with allure.step("Кликнуть по ссылке «Личный кабинет»"):
            personal_account_link = wait.until(
                EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_LINK)
            )
            personal_account_link.click()

        with allure.step("Подтвердить, что открылась страница профиля"):
            wait.until(EC.visibility_of_element_located(PersonalAccountLocators.PROFILE_NAME))

        with allure.step("Кликнуть по логотипу Stellar Burgers"):
            logo = wait.until(
                EC.element_to_be_clickable(MainPageLocators.LOGO)
            )
            logo.click()

        with allure.step("Проверить, что открылась главная страница конструктора"):
            header = wait.until(
                EC.visibility_of_element_located(MainPageLocators.MAIN_HEADER)
            )
            assert header.is_displayed(), "Заголовок 'Соберите бургер' не появился — переход не выполнен"
            allure.attach(driver.current_url, name="URL после клика", attachment_type=allure.attachment_type.TEXT)
            