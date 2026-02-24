"""
Файл с локаторами для тестирования Stellar Burgers
Тестовый стенд: https://stellarburgers.education-services.ru/
"""

from selenium.webdriver.common.by import By

class AuthLocators:
    """Локаторы для страниц авторизации и регистрации"""
    
    # Форма регистрации
    REGISTER_NAME = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    REGISTER_EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    REGISTER_PASSWORD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    
    # Форма входа
    LOGIN_EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    LOGIN_PASSWORD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    
    # Ссылки
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")
    
    # Ошибки
    ERROR_MESSAGE = (By.XPATH, "//p[contains(@class, 'input__error')]")


class MainPageLocators:
    """Локаторы для главной страницы (Конструктор)"""
    
    MAIN_HEADER = (By.XPATH, "//h1[text()='Соберите бургер']")
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    
    # Навигация
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
    ORDERS_FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")
    PERSONAL_ACCOUNT_LINK = (By.XPATH, "//p[text()='Личный Кабинет']")
    
    # Логотип
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a")
    
    # Разделы ингредиентов
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")
    
    # Заголовки разделов
    BUNS_HEADER = (By.XPATH, "//h2[text()='Булки']")
    SAUCES_HEADER = (By.XPATH, "//h2[text()='Соусы']")
    FILLINGS_HEADER = (By.XPATH, "//h2[text()='Начинки']")

    # Активная вкладка
    ACTIVE_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]")
    TAB_SPAN = (By.XPATH, ".//span")

    # Кнопка Оформить заказ
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

class PersonalAccountLocators:
    """Локаторы для страницы Личного кабинета"""
    
    PROFILE_NAME = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    PROFILE_EMAIL = (By.XPATH, "//label[text()='Логин']/following-sibling::input")
    
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")
    
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    