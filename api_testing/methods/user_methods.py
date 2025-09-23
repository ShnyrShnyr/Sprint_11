import allure
import requests
from api_testing.data import Data
from api_testing.helpers import make_register_data


class RegisterUser:
    # метод создания нового пользователя возвращает response
    @allure.step("Метод регистрации нового пользователя возвращает response")
    def register_user_and_return_response(self):
        payload = make_register_data()
        # отправляем запрос на регистрацию и сохраняем ответ в переменную response
        response = requests.post(Data.BASE_URL + Data.REGISTER_URL, payload)
        # возвращаем response
        return response

    @allure.step("Ввод логина уже зарегистрированного пользователя")
    def register_user_already_exist(self):
        response = requests.post(Data.BASE_URL+Data.REGISTER_URL, data=Data.REGISTER_USER_ALREADY_EXIST, headers={'Content-Type': 'application/json'})
        return response

class AuthUser:

    @allure.step("Авторизация пользователя")
    def auth_user(self, payload):
        response = requests.post(Data.BASE_URL + Data.AUTH_URL, data=payload)
        return response

