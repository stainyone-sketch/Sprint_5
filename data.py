class TestData:
    """Класс с тестовыми данными"""
    
    # Данные для регистрации
    USER_NAME = "Никита"
    USER_PASSWORD = "123456"
    USER_INVALID_PASSWORD = "12345"
    USER_PASSWORD_TOO_SHORT = "123"
    
    # Данные для входа
    EXISTING_USER_EMAIL = "testuser@yandex.ru"  # Существующий пользователь
    EXISTING_USER_PASSWORD = "password123"
    
    # Невалидные данные
    INVALID_EMAIL = "invalid-email"
    EMPTY_NAME = ""
    
    # Ожидаемые сообщения об ошибках
    ERROR_INVALID_PASSWORD = "Некорректный пароль"
    ERROR_USER_EXISTS = "Такой пользователь уже существует"
    ERROR_REQUIRED_FIELD = "Поле обязательно для заполнения"
    
    # URL страниц
    BASE_URL = "https://stellarburgers.education-services.ru/"
    LOGIN_URL = f"{BASE_URL}login"
    REGISTER_URL = f"{BASE_URL}register"
    FORGOT_PASSWORD_URL = f"{BASE_URL}forgot-password"
    PROFILE_URL = f"{BASE_URL}account/profile"


class IngredientData:
    """Данные об ингредиентах"""
    
    BUNS = [
        {"name": "Флюоресцентная булка R2-D3", "price": 988, "type": "bun"},
        {"name": "Краторная булка N-200i", "price": 1255, "type": "bun"}
    ]
    
    SAUCES = [
        {"name": "Соус Spicy-X", "price": 90, "type": "sauce"},
        {"name": "Соус фирменный Space Sauce", "price": 80, "type": "sauce"},
        {"name": "Соус традиционный галактический", "price": 15, "type": "sauce"},
        {"name": "Соус с шипами Антарианского плоскоходца", "price": 88, "type": "sauce"}
    ]
    
    FILLINGS = [
        {"name": "Мясо бессмертных моллюсков Protostomia", "price": 1337, "type": "main"},
        {"name": "Говяжий метеорит (отбивная)", "price": 3000, "type": "main"},
        {"name": "Биокотлета из марсианской Магнолии", "price": 424, "type": "main"},
        {"name": "Филе Люминесцентного тетраодонтимформа", "price": 988, "type": "main"}
    ]
    
    ALL_INGREDIENTS = BUNS + SAUCES + FILLINGS
    