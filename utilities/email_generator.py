import random
import string
import time


class EmailGenerator:
    
    def __init__(self, base_name="nickyelizarov"):
        self.base_name = base_name
        self.domains = ["yandex.ru", "ya.ru", "gmail.com", "mail.ru"]
    
    def generate_with_timestamp(self, domain=None):
        if domain is None:
            domain = self.domains[0]
        timestamp = int(time.time())
        return f"{self.base_name}{timestamp}@{domain}"
    
    def generate_with_random_digits(self, digits=5, domain=None):
        if domain is None:
            domain = self.domains[0]
        random_digits = ''.join(random.choices(string.digits, k=digits))
        return f"{self.base_name}{random_digits}@{domain}"
    
    def generate_custom(self, prefix, suffix="", domain="yandex.ru"):
        return f"{prefix}{suffix}@{domain}"
    
    def generate_bulk(self, count=10, domain="yandex.ru"):
        emails = []
        for i in range(count):
            random_digits = ''.join(random.choices(string.digits, k=5))
            emails.append(f"{self.base_name}{random_digits}_{i}@{domain}")
        return emails
    