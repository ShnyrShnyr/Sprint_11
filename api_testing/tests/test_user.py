import re
import allure
from types import NoneType
from jsonschema import validate
from api_testing.data import Data
from api_testing.methods.user_methods import RegisterUser, AuthUser


@allure.description("Проверка регистрации пользователей")
class TestRegisterUser:
    @allure.title("Проверка статуса кода")
    def test_create_user(self):
        user = RegisterUser()
        response = user.register_user_and_return_response()
        assert response.status_code == Data.REGISTER_RESP_CODE, f'Получен статус {response.status_code}. Ожидается {Data.REGISTER_RESP_CODE}'

        data = response.json()
        # Проверяем ключи верхнего уровня
        assert "user" in data, "В ответе нет ключа 'user'"
        assert "access_token" in data, "В ответе нет ключа 'access_token'"

        # Проверяем поле user
        user = data["user"]
        assert isinstance(user, dict), "'user' должен быть объектом"

        assert "id" in user, "В 'user' нет ключа 'id'"
        assert isinstance(user["id"], int), "'user.id' должен быть целым числом"

        assert "name" in user, "В 'user' нет ключа 'name'"
        assert isinstance(user["name"], str), "'user.name' должен быть строкой"
        assert user["name"] == "User", f"Неверное имя пользователя: {user['name']}"

        assert "email" in user, "В 'user' нет ключа 'email'"
        assert isinstance(user["email"], str), "'user.email' должен быть строкой"
        # опционально: проверка формата email
        assert re.match(r"[^@]+@[^@]+\.[^@]+", user["email"]), f"Неверный формат email: {user['email']}"

        # Проверяем поле access_token
        token_block = data["access_token"]
        assert isinstance(token_block, dict), "'access_token' должен быть объектом"
        assert "access_token" in token_block, "В 'access_token' нет ключа 'access_token'"

        token = token_block["access_token"]
        assert isinstance(token, str), "Токен должен быть строкой"
        # проверка, что это JWT (три части, разделённые точками)
        parts = token.split(".")
        assert len(parts) == 3, "Токен не похож на JWT (ожидается три части, разделённые точками)"
        for part in parts:
            assert re.match(r"^[A-Za-z0-9\-_]+$", part), "Часть JWT содержит недопустимые символы"


    @allure.title("Проверка структуры ответа и типов данных")
    def test_schema_validation(self):
        user = RegisterUser()
        response = user.register_user_and_return_response()
        data = response.json()
        return validate(instance=data, schema=Data.SCHEMA)


    @allure.title("Повторная регистрация")
    def test_register_user_already_exist(self):
        user = RegisterUser()
        response = user.register_user_already_exist()
        assert response.status_code == 400, f'Получен статус {response.status_code}. Ожидается 400'
        assert response.text == Data.REGISTER_USER_ALREADY_EXIST_RESPONSE_BODY, 'Тело ответа при повторной регистрации отличается от заявленного'


@allure.description("Проверка авторизации пользователей")
class TestAuthUser:
    @allure.title("Проверка статуса кода")
    def test_auth_user(self):
        user = AuthUser()
        response = user.auth_user(Data.USER_LOGIN_DATA)
        assert response.status_code == Data.AUTH_CODE, f'Получен статус {response.status_code}. Ожидается {Data.AUTH_CODE}'

        data = response.json()
        # Проверяем ключи верхнего уровня
        assert "user" in data, "В ответе нет ключа 'user'"
        assert "token" in data, "В ответе нет ключа 'access_token'"

         #Проверяем поле user
        user = data["user"]
        assert isinstance(user, dict), "'user' должен быть объектом"

        assert "id" in user, "В 'user' нет ключа 'id'"
        assert isinstance(user["id"], int), "'user.id' должен быть целым числом"

        assert "name" in user, "В 'user' нет ключа 'name'"
        assert isinstance(user["name"], str), "'user.name' должен быть строкой"
        assert user["name"] == "User", f"Неверное имя пользователя: {user['name']}"

        assert "email" in user, "В 'user' нет ключа 'email'"
        assert isinstance(user["email"], str), "'user.email' должен быть строкой"
        # опционально: проверка формата email
        assert re.match(r"[^@]+@[^@]+\.[^@]+", user["email"]), f"Неверный формат email: {user['email']}"

        assert "avatar" in user, "В 'user' нет ключа 'avatar'"
        assert isinstance(user["avatar"], NoneType), "'user.avatar' должен быть None"

        assert "admin" in user, "В 'user' нет ключа 'admin'"
        assert isinstance(user["admin"], bool), "'user.admin' должен быть булево"

        # Проверяем поле access_token
        token_block = data["token"]
        assert isinstance(token_block, dict), "'access_token' должен быть объектом"
        assert "access_token" in token_block, "В 'token' нет ключа 'access_token'"

        token = token_block["access_token"]
        assert isinstance(token, str), "Токен должен быть строкой"
        # проверка, что это JWT (три части, разделённые точками)
        parts = token.split(".")
        assert len(parts) == 3, "Токен не похож на JWT (ожидается три части, разделённые точками)"
        for part in parts:
            assert re.match(r"^[A-Za-z0-9\-_]+$", part), "Часть JWT содержит недопустимые символы"
