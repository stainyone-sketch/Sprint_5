# URL сайта
BASE_URL = "https://stellarburgers.education-services.ru/"

LOGIN_URL = f"{BASE_URL}login"
REGISTER_URL = f"{BASE_URL}register"
FORGOT_PASSWORD_URL = f"{BASE_URL}forgot-password"
PROFILE_URL = f"{BASE_URL}account/profile"
MAIN_PAGE_URL = BASE_URL

# Временные ожидания (в секундах)
DEFAULT_TIMEOUT = 10
SHORT_TIMEOUT = 3
LONG_TIMEOUT = 20

# Размеры окна браузера
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080

# Типы ингредиентов
BUN_TYPE = "bun"
SAUCE_TYPE = "sauce"
FILLING_TYPE = "main"

# Статусы заказа
ORDER_STATUS_DONE = "Выполнен"
ORDER_STATUS_PENDING = "Готовится"
ORDER_STATUS_CANCELLED = "Отменён"

# Сообщения об ошибках
ERROR_MESSAGES = {
    "invalid_password": "Некорректный пароль",
    "user_exists": "Такой пользователь уже существует",
    "required_field": "Поле обязательно для заполнения",
    "invalid_email": "Введите корректный email"
}

# CSS классы для проверки состояний
ACTIVE_TAB_CLASS = "tab_tab_type_current"
DISABLED_BUTTON_CLASS = "button_disabled"
