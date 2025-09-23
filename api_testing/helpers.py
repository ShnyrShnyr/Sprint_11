import string
import random


def make_register_data():
    # генерируем логин, пароль и подтверждение пароля
    email = f'{generate_random_string(10)}@ya.ru'
    password = generate_random_string(8)
    # собираем тело запроса
    payload = {
        "email": email,
        "password": password,
        "submitPassword": password
    }
    return payload

def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for _ in range(length))
    return random_string

