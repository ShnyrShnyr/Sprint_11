from random import random


class Data:
    BASE_URL = 'https://qa-desk.stand.praktikum-services.ru/api/'
    REGISTER_URL = 'signup'
    AUTH_URL = 'signin'
    CREATE_AD_URL = 'create-listing'
    UPDATE_AD_URL = 'update-offer/'
    LISTING_URL = 'listings/1'
    DELETE_URL = 'listings/'

    REGISTER_RESP_CODE = 201
    SCHEMA = {
        "type": "object",
        "properties": {
            "user": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "name": {"type": "string"},
                    "email": {"type": "string", "format": "email"}
                },
                "required": ["id", "name", "email"]
            },
            "access_token": {
                "type": "object",
                "properties": {
                    "access_token": {"type": "string"}
                },
                "required": ["access_token"]
            }
        },
        "required": ["user", "access_token"]
    }
    REGISTER_USER_ALREADY_EXIST = '{"email": "shnyrin_23@ya.ru", "password": "Password23", "submitPassword": "Password23"}'
    REGISTER_USER_ALREADY_EXIST_RESPONSE_BODY = '{"statusCode":400,"message":"Почта уже используется"}'

    USER_LOGIN_DATA = {"email": "shnyrin_23@ya.ru", "password": "Password23"}
    AUTH_CODE = 201
    AUTH_RESPONSE_BODY = '{"user": {"id": 15263,"name": "User","email": "shnyrin_23@ya.ru","avatar": null,"admin": false},\
    "token": {"access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6MTUyNjMsImVtYWlsIjoic2hueXJpbl8yM0B5YS5ydSIsIm5\
    hbWUiOiJVc2VyIiwiaWF0IjoxNzU4NDg0MzQ4LCJleHAiOjE3NTg1NzA3NDh9.kM4IC_8c4x5BJhio8OU23X_40csmAIwZtio0wsz_ujU"}}'

    CREATE_AD_CODE = 201
    CREATE_AD_REQUEST_BODY = {
        "name": "Метеоритный дождь с доставкой",
        "category": 'Технологии',
        "condition": "Б/У",
        "city": "Москва",
        "description": "Прошел по касательной к системе \"Проксимы Центавра\" и на 90% сохранил свое первоначальное состояние. Уже приближается к вашей солнечной системе. Будете заказывать точное попадание +/- меридиан?",
        "price": "999",
        "images": None
    }
    CATEGORY_LIST = ['Авто','Садоводство', 'Хобби', 'Книги', 'Технологии']

    UPDATE_AD_CODE = 200
    UPDATE_FOREIGN_AD_CODE = 401
    UPDATE_FOREIGN_AD_RESPONSE_BODY_401 = {'error': 'Unauthorized','message': 'Оффер не найден или у вас нет прав на его редактирование','statusCode': 401}

    DELETE_AD_CODE = 200
    DELETE_AD_RESPONSE = {'message': 'Объявление удалено успешно'}





