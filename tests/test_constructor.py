import allure
import time
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators


def is_element_in_viewport(driver, element):
    """Проверяет, находится ли элемент в видимой области окна браузера."""
    return driver.execute_script("""
        var rect = arguments[0].getBoundingClientRect();
        return (
            rect.top >= 0 &&
            rect.left >= 0 &&
            rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
            rect.right <= (window.innerWidth || document.documentElement.clientWidth)
        );
    """, element)


@allure.epic("Конструктор")
@allure.feature("Переход между разделами")
class TestConstructorSections:

    @allure.title("Проверка переключения между разделами конструктора")
    @allure.description("Последовательно кликаем по вкладкам «Соусы», «Начинки», «Булки» и проверяем, что заголовок раздела становится видимым, а вкладка активной")
    def test_switch_between_sections(self, driver, wait):
        with allure.step("Открыть главную страницу конструктора"):
            driver.get("https://stellarburgers.education-services.ru/")

        # Проверяем, что по умолчанию активна вкладка «Булки»
        with allure.step("Проверить, что изначально активна вкладка «Булки»"):
            active_tab = wait.until(EC.presence_of_element_located(MainPageLocators.ACTIVE_TAB))
            active_tab_text = active_tab.find_element(*MainPageLocators.TAB_SPAN).text
            assert active_tab_text == "Булки", "По умолчанию активна не та вкладка"

        # Клик по вкладке «Соусы»
        with allure.step("Кликнуть по вкладке «Соусы»"):
            sauces_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.SAUCES_TAB))
            sauces_tab.click()
            time.sleep(0.5)  # ждём анимацию прокрутки

        with allure.step("Проверить, что заголовок «Соусы» виден и вкладка активна"):
            sauces_header = wait.until(EC.visibility_of_element_located(MainPageLocators.SAUCES_HEADER))
            assert is_element_in_viewport(driver, sauces_header), "Заголовок «Соусы» не в видимой области"
            active_tab = driver.find_element(*MainPageLocators.ACTIVE_TAB)
            assert active_tab.find_element(*MainPageLocators.TAB_SPAN).text == "Соусы", "Вкладка «Соусы» не стала активной"

        # Клик по вкладке «Начинки»
        with allure.step("Кликнуть по вкладке «Начинки»"):
            fillings_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.FILLINGS_TAB))
            fillings_tab.click()
            time.sleep(0.5)

        with allure.step("Проверить, что заголовок «Начинки» виден и вкладка активна"):
            fillings_header = wait.until(EC.visibility_of_element_located(MainPageLocators.FILLINGS_HEADER))
            assert is_element_in_viewport(driver, fillings_header), "Заголовок «Начинки» не в видимой области"
            active_tab = driver.find_element(*MainPageLocators.ACTIVE_TAB)
            assert active_tab.find_element(*MainPageLocators.TAB_SPAN).text == "Начинки", "Вкладка «Начинки» не стала активной"

        # Клик по вкладке «Булки»
        with allure.step("Кликнуть по вкладке «Булки»"):
            buns_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.BUNS_TAB))
            buns_tab.click()
            time.sleep(0.5)

        with allure.step("Проверить, что заголовок «Булки» виден и вкладка активна"):
            buns_header = wait.until(EC.visibility_of_element_located(MainPageLocators.BUNS_HEADER))
            assert is_element_in_viewport(driver, buns_header), "Заголовок «Булки» не в видимой области"
            active_tab = driver.find_element(*MainPageLocators.ACTIVE_TAB)
            assert active_tab.find_element(*MainPageLocators.TAB_SPAN).text == "Булки", "Вкладка «Булки» не стала активной"
            