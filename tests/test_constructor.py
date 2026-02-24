import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators
from helpers import is_element_in_viewport, wait_for_element_in_viewport, wait_for_active_tab
from constants import MAIN_PAGE_URL


@allure.epic("Конструктор")
@allure.feature("Переход между разделами")
class TestConstructorSections:

    @allure.title("Проверка начальной активной вкладки")
    @allure.description("Проверяем, что при открытии конструктора активна вкладка «Булки»")
    def test_initial_active_tab(self, driver, wait):
        with allure.step("Открыть главную страницу конструктора"):
            driver.get(MAIN_PAGE_URL)

        with allure.step("Проверить, что активна вкладка «Булки»"):
            active_tab = wait.until(EC.presence_of_element_located(MainPageLocators.ACTIVE_TAB))
            active_tab_text = active_tab.find_element(*MainPageLocators.TAB_SPAN).text
            assert active_tab_text == "Булки", f"Ожидалась вкладка 'Булки', а активна '{active_tab_text}'"

    @pytest.mark.parametrize(
        "tab_name, tab_locator, header_locator",
        [
            ("Соусы", MainPageLocators.SAUCES_TAB, MainPageLocators.SAUCES_HEADER),
            ("Начинки", MainPageLocators.FILLINGS_TAB, MainPageLocators.FILLINGS_HEADER),
            ("Булки", MainPageLocators.BUNS_TAB, MainPageLocators.BUNS_HEADER),
        ]
    )
    @allure.title("Переход к разделу «{tab_name}»")
    @allure.description("Проверяем, что клик по вкладке переключает на соответствующий раздел")
    def test_switch_to_tab(self, driver, wait, tab_name, tab_locator, header_locator):
        with allure.step("Открыть главную страницу конструктора"):
            driver.get(MAIN_PAGE_URL)

        with allure.step(f"Кликнуть по вкладке «{tab_name}»"):
            tab = wait.until(EC.element_to_be_clickable(tab_locator))
            driver.execute_script("arguments[0].click();", tab)  # добавил клик через JS, чтобы решить проблему изначально активной вкладки Булки

        with allure.step(f"Дождаться, что вкладка «{tab_name}» стала активной"):
            wait_for_active_tab(driver, tab_name)

        with allure.step(f"Дождаться, что заголовок раздела «{tab_name}» появился в видимой области"):
            wait_for_element_in_viewport(driver, header_locator)

        with allure.step(f"Проверить, что заголовок раздела «{tab_name}» видим и вкладка активна"):
            header = driver.find_element(*header_locator)
            assert is_element_in_viewport(driver, header), f"Заголовок раздела «{tab_name}» не в видимой области"
            active_tab = driver.find_element(*MainPageLocators.ACTIVE_TAB)
            active_tab_text = active_tab.find_element(*MainPageLocators.TAB_SPAN).text
            assert active_tab_text == tab_name, f"Активна вкладка '{active_tab_text}', ожидалась '{tab_name}'"