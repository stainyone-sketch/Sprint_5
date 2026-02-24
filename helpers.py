"""
Вспомогательные функции для тестов
"""
import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def generate_random_string(length=10):
    """Генерация случайной строки заданной длины"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))


def generate_unique_email(domain="yandex.ru"):
    """Генерация уникального email"""
    random_digits = ''.join(random.choices(string.digits, k=5))
    random_name = generate_random_string(8)
    return f"{random_name}{random_digits}@{domain}"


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