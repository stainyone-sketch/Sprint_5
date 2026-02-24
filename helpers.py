"""
Вспомогательные функции для тестов
"""
import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from locators import MainPageLocators
from faker import Faker

fake = Faker()

def generate_random_string(length=10):
    """Генерирует случайную строку заданной длины."""
    return fake.pystr(min_chars=length, max_chars=length)

def generate_unique_email(domain=None):
    """Генерирует уникальный email с указанным доменом или случайным."""
    if domain:
        name = fake.user_name()
        return f"{name}@{domain}"
    else:
        return fake.email()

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

def wait_for_element_in_viewport(driver, locator, timeout=10):
    """Ожидает, пока элемент, найденный по локатору, не окажется в видимой области окна."""
    def _element_in_viewport(driver):
        element = driver.find_element(*locator)
        return is_element_in_viewport(driver, element)
    return WebDriverWait(driver, timeout).until(_element_in_viewport)

def wait_for_active_tab(driver, expected_tab_text, timeout=10):
    """Ожидает, что активная вкладка содержит ожидаемый текст."""
    def _active_tab_has_text(driver):
        active_tab = driver.find_element(*MainPageLocators.ACTIVE_TAB)
        return active_tab.find_element(*MainPageLocators.TAB_SPAN).text == expected_tab_text
    return WebDriverWait(driver, timeout).until(_active_tab_has_text)

def wait_and_click(driver, locator, timeout=10):
    """Ожидание элемента и клик по нему"""
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        return True
    except TimeoutException:
        return False


def wait_and_send_keys(driver, locator, text, timeout=10):
    """Ожидание элемента и ввод текста"""
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()
        element.send_keys(text)
        return True
    except TimeoutException:
        return False


def is_element_visible(driver, locator, timeout=5):
    """Проверка видимости элемента"""
    try:
        WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
        return True
    except TimeoutException:
        return False


def get_current_url(driver):
    """Получение текущего URL"""
    return driver.current_url


def scroll_to_element(driver, element):
    """Прокрутка страницы до элемента"""
    driver.execute_script("arguments[0].scrollIntoView();", element)


def highlight_element(driver, element):
    """Подсветка элемента (для отладки)"""
    driver.execute_script(
        "arguments[0].style.border='3px solid red'", 
        element
    )