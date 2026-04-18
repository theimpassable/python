import json
import re

def validate_user_data(data):
    errors = []
    
    if not data['login']:
        errors.append("Логин не может быть пустым")
    elif len(data['login']) < 3:
        errors.append("Логин должен содержать минимум 3 символа")
    
    if not data['password']:
        errors.append("Пароль не может быть пустым")
    elif len(data['password']) < 4:
        errors.append("Пароль должен содержать минимум 4 символа")
    
    if not data['name']:
        errors.append("Имя не может быть пустым")
    elif not re.match(r"^[a-zA-Zа-яА-ЯёЁ\s\-]+$", data['name']):
        errors.append("Имя может содержать только буквы, пробелы и дефисы")
    
    if data['age']:
        try:
            age_int = int(data['age'])
            if not 1 <= age_int <= 120:
                errors.append("Возраст должен быть от 1 до 120 лет")
        except ValueError:
            errors.append("Возраст должен быть целым числом")
    else:
        errors.append("Возраст не может быть пустым")
    
    if not data['city']:
        errors.append("Город не может быть пустым")
    elif not re.match(r"^[a-zA-Zа-яА-ЯёЁ\s\-]+$", data['city']):
        errors.append("Город может содержать только буквы, пробелы и дефисы")
    
    if not data['phone']:
        errors.append("Телефон не может быть пустым")
    else:
        clean_phone = re.sub(r'[\s\-\(\)]', '', data['phone'])
        if not re.match(r"^\+?[\d]{5,15}$", clean_phone):
            errors.append("Телефон должен содержать от 5 до 15 цифр, может начинаться с +")
    
    if not data['email']:
        errors.append("Email не может быть пустым")
    else:
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not re.match(pattern, data['email']):
            errors.append("Введите корректный email (например, name@domain.com)")
    
    return errors

def check_login_exists(login):
    try:
        with open('data/users.json', 'r', encoding='utf-8') as file:
            users_data = json.load(file)
            for user in users_data:
                if user.get('login') == login:
                    return True
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return False