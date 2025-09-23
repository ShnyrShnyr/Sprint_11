import allure
from types import NoneType
from api_testing.data import Data
from api_testing.methods.ad_methods import AdMethods


@allure.description("Создание заказа")
class TestAd:
    @allure.title("Создание объявления. Проверка кода ответа, структуры и типов данных")
    def test_create_ad(self, take_access_token, random_category_in_request_create_ad):
        ad = AdMethods()
        header = take_access_token
        data = random_category_in_request_create_ad
        response = ad.create_ad(data, header)
        assert response.status_code == Data.CREATE_AD_CODE, f'Ожидается код ответа {Data.CREATE_AD_CODE}. Получен {response.status_code}'

        data = response.json()
        # Проверяем ключи ответа
        assert "category" in data, "В ответе нет ключа 'category'"
        assert "city" in data, "В ответе нет ключа 'city'"
        assert "condition" in data, "В ответе нет ключа 'condition'"
        assert "description" in data, "В ответе нет ключа 'description'"
        assert "img1" in data, "В ответе нет ключа 'img1'"
        assert "img2" in data, "В ответе нет ключа 'img2'"
        assert "img3" in data, "В ответе нет ключа 'img3'"
        assert "isFavorite" in data, "В ответе нет ключа 'isFavorite'"
        assert "name" in data, "В ответе нет ключа 'name'"
        assert "createdAt" in data, "В ответе нет ключа 'createdAt'"
        assert "updatedAt" in data, "В ответе нет ключа 'updatedAt'"
        assert "owner" in data, "В ответе нет ключа 'owner'"
        assert "id" in data, "В ответе нет ключа 'id'"
        assert "price" in data, "В ответе нет ключа 'price'"

        # Проверяем типы данных
        assert isinstance(data["category"],str)
        assert isinstance(data["city"],str)
        assert isinstance(data["condition"], str)
        assert isinstance(data["description"], str)
        assert isinstance(data["img1"], str)
        assert isinstance(data["img2"], NoneType)
        assert isinstance(data["img3"], NoneType)
        assert isinstance(data["isFavorite"], NoneType)
        assert isinstance(data["name"], str)
        assert isinstance(data["owner"], int)
        assert isinstance(data["price"], int)
        assert isinstance(data["id"], int)
        assert isinstance(data["createdAt"], str)
        assert isinstance(data["updatedAt"], str)

    @allure.title("Изменить объявления. Проверка кода ответа, структуры и типов данных")
    def test_update_ad(self, take_access_token):
        ad = AdMethods()
        header = take_access_token
        data_before = Data.CREATE_AD_REQUEST_BODY.get('name')
        response = ad.update_ad(Data.CREATE_AD_REQUEST_BODY, header)
        assert response.status_code == Data.UPDATE_AD_CODE, f'Ожидается код ответа {Data.UPDATE_AD_CODE}. Получен {response.status_code}'
        data_after = response.json()['name']
        assert data_after != data_before, "Название объявления не изменилось"

        # Проверяем ключи ответа
        data = response.json()
        assert "category" in data, "В ответе нет ключа 'category'"
        assert "city" in data, "В ответе нет ключа 'city'"
        assert "condition" in data, "В ответе нет ключа 'condition'"
        assert "description" in data, "В ответе нет ключа 'description'"
        assert "img1" in data, "В ответе нет ключа 'img1'"
        assert "img2" in data, "В ответе нет ключа 'img2'"
        assert "img3" in data, "В ответе нет ключа 'img3'"
        assert "isFavorite" in data, "В ответе нет ключа 'isFavorite'"
        assert "name" in data, "В ответе нет ключа 'name'"
        assert "createdAt" in data, "В ответе нет ключа 'createdAt'"
        assert "updatedAt" in data, "В ответе нет ключа 'updatedAt'"
        assert "owner" in data, "В ответе нет ключа 'owner'"
        assert "id" in data, "В ответе нет ключа 'id'"
        assert "price" in data, "В ответе нет ключа 'price'"

        # Проверяем типы данных
        assert isinstance(data["category"],str), "Значение категории не строка"
        assert isinstance(data["city"],str), "Значение города не строка"
        assert isinstance(data["condition"], str), "Значение условия не строка"
        assert isinstance(data["description"], str), "Значение описания не строка"
        assert isinstance(data["img1"], str), "Значение фото не строка"
        assert isinstance(data["img2"], NoneType)
        assert isinstance(data["img3"], NoneType)
        assert isinstance(data["isFavorite"], NoneType)
        assert isinstance(data["name"], str), "Значение названия объявления не строка"
        assert isinstance(data["owner"], int), "Значение пользователя не число"
        assert isinstance(data["price"], int), "Значение пользователя не число"
        assert isinstance(data["id"], int), "Значение пользователя не число"
        assert isinstance(data["createdAt"], str), "Значение даты создания не строка"
        assert isinstance(data["updatedAt"], str), "Значение даты изменения не строка"

    @allure.title("Изменить объявления. Проверка кода ответа, структуры и типов данных")
    def test_update_ad(self, take_access_token):
        ad = AdMethods()
        header = take_access_token
        response = ad.update_foreign_ad(header)
        assert response.status_code == Data.UPDATE_FOREIGN_AD_CODE, f'Ожидается код ответа {Data.UPDATE_AD_CODE}. Получен {response.status_code}'
        assert response.json() == Data.UPDATE_FOREIGN_AD_RESPONSE_BODY_401, f'Ожидается ответ {Data.UPDATE_FOREIGN_AD_RESPONSE_BODY_401}. Получен {response.json()}'

    @allure.title("Успешное удаление объявления")
    def test_delete_ad(self, take_access_token):
        ad = AdMethods()
        header = take_access_token
        response = ad.delete_ad(header)
        print(response.json())
        assert response.status_code == Data.DELETE_AD_CODE, f'Ожидается код ответа {Data.DELETE_AD_CODE}. Получен {response.status_code}'
        assert response.json() == Data.DELETE_AD_RESPONSE, f'Ожидается ответ {Data.DELETE_AD_RESPONSE}. Получен {response.json()}'
