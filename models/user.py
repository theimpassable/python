import re

class User:
    def __init__(self, name, age, city, phone, email):
        self.name = name
        self.age = age
        self.city = city
        self.phone = phone
        self.email = email
        self._validate_all()
    
    def _validate_all(self):
        self._validate_name()
        self._validate_age()
        self._validate_city()
        self._validate_phone()
        self._validate_email()
    
    def _validate_name(self):
        if not self.name or not isinstance(self.name, str):
            raise ValueError("Имя не может быть пустым.")
        if not re.match(r"^[a-zA-Zа-яА-ЯёЁ\s\-]+$", self.name):
            raise ValueError("Имя может содержать только буквы, пробелы и дефисы.")
    
    def _validate_age(self):
        try:
            age_int = int(self.age)
            if not 1 <= age_int <= 120:
                raise ValueError("Возраст должен быть от 1 до 120 лет.")
        except (ValueError, TypeError):
            raise ValueError("Возраст должен быть целым числом.")
    
    def _validate_city(self):
        if not self.city or not isinstance(self.city, str):
            raise ValueError("Город не может быть пустым.")
        if not re.match(r"^[a-zA-Zа-яА-ЯёЁ\s\-]+$", self.city):
            raise ValueError("Город может содержать только буквы, пробелы и дефисы.")
    
    def _validate_phone(self):
        if not self.phone:
            raise ValueError("Телефон не может быть пустым.")
        clean_phone = re.sub(r'[\s\-\(\)]', '', self.phone)
        if not re.match(r"^\+?[\d]{5,15}$", clean_phone):
            raise ValueError("Телефон должен содержать от 5 до 15 цифр, может начинаться с +.")
    
    def _validate_email(self):
        if not self.email:
            raise ValueError("Email не может быть пустым.")
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not re.match(pattern, self.email):
            raise ValueError("Введите корректный email (например, name@domain.com).")
    
    def get_info(self):
        return {
            "Имя": self.name,
            "Возраст": self.age,
            "Город": self.city,
            "Телефон": self.phone,
            "Почта": self.email
        }
    
    def __str__(self):
        return f"User: {self.name}, {self.age} лет, {self.city}"