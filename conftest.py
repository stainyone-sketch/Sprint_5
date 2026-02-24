import pytest
import allure
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, MainPageLocators
from constants import BASE_URL
from data import TestData
from faker import Faker

@pytest.fixture(scope="function")
def driver():
    """Фикстура для запуска и закрытия браузера"""
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    yield driver
    driver.quit()

fake = Faker()

@pytest.fixture(scope="function")
def unique_email():
    name = fake.user_name()
    timestamp = int(time.time() * 1000) # Faker хорош, но иногда по умолчанию генерит повторяющиеся мейлы. Решаем.
    return f"{name}_{timestamp}@yandex.ru"

@pytest.fixture(scope="function")
def registered_user(driver, unique_email):
    """Создание зарегистрированного пользователя"""
    user_data = {
        "name": TestData.USER_NAME,
        "email": unique_email,
        "password": TestData.USER_PASSWORD
    }
    
    driver.get(BASE_URL)
    
    # Кликаем на "Войти в аккаунт"
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(MainPageLocators.LOGIN_ACCOUNT_BUTTON)
    ).click()
    
    # Переходим на страницу регистрации
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(AuthLocators.REGISTER_LINK)
    ).click()
    
    # Заполняем форму
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(AuthLocators.REGISTER_NAME)
    ).send_keys(user_data["name"])
    
    driver.find_element(*AuthLocators.REGISTER_EMAIL).send_keys(user_data["email"])
    driver.find_element(*AuthLocators.REGISTER_PASSWORD).send_keys(user_data["password"])
    driver.find_element(*AuthLocators.REGISTER_BUTTON).click()
    
    # Ждем перехода на страницу входа
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON)
    )
    
    return user_data


@pytest.fixture(scope="function")
def logged_in_user(driver, registered_user):
    """Авторизованный пользователь"""
    
    # Вводим логин и пароль
    driver.find_element(*AuthLocators.LOGIN_EMAIL).send_keys(registered_user["email"])
    driver.find_element(*AuthLocators.LOGIN_PASSWORD).send_keys(registered_user["password"])
    driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
    
    # Ждём появления кнопки «Оформить заказ» — признак успешной авторизации
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']"))
    )
    
    return registered_user


@pytest.fixture(scope="function")
def go_to_login_page(driver):
    """Переход на страницу входа"""
    
    def _go_to_login_page():
        driver.get(BASE_URL)
        
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.LOGIN_ACCOUNT_BUTTON)
        ).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON)
        )
    
    return _go_to_login_page


@pytest.fixture(scope="function")
def go_to_register_page(driver):
    """Переход на страницу регистрации"""
    
    def _go_to_register_page():
        driver.get(BASE_URL)
        
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.LOGIN_ACCOUNT_BUTTON)
        ).click()
        
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(AuthLocators.REGISTER_LINK)
        ).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AuthLocators.REGISTER_BUTTON)
        )
    
    return _go_to_register_page


@pytest.fixture(scope="function")
def go_to_forgot_password_page(driver):
    """Переход на страницу восстановления пароля"""
    
    def _go_to_forgot_password_page():
        driver.get(BASE_URL)
        
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.LOGIN_ACCOUNT_BUTTON)
        ).click()
        
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(AuthLocators.FORGOT_PASSWORD_LINK)
        ).click()
        
        # Ждем появления кнопки "Восстановить" на странице восстановления пароля
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//button[text()='Восстановить']"))
        )
    
    return _go_to_forgot_password_page


@pytest.fixture(scope="function")
def wait(driver):
    """WebDriverWait для переиспользования"""
    return WebDriverWait(driver, 10)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        # Получаем драйвер из фикстуры
        driver = item.funcargs.get("driver")
        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG
            )
            