import allure
import requests
from api_testing.data import Data
from requests_toolbelt import MultipartEncoder


class AdMethods:

    @allure.step("Создание объявления")
    def create_ad(self, payload, header):
        payload["images"] = ('space-1728314_1280.jpg', open('tests/files/space-1728314_1280.jpg', 'rb'), 'image/jpeg')
        m = MultipartEncoder(fields=payload)
        headers = header.copy()
        headers['Content-Type'] = m.content_type
        response = requests.post(Data.BASE_URL + Data.CREATE_AD_URL, headers=headers, data=m)
        return response

    @allure.step("Редактирование объявления")
    def update_ad(self, payload, header):
        response_create = self.create_ad(payload, header)
        id_ad = response_create.json()['id']
        payload['name'] = payload.get('name')*2
        update_url = f'{Data.BASE_URL}{Data.UPDATE_AD_URL}{id_ad}'
        response = requests.patch(update_url, headers=header, data=payload)
        return response

    @allure.step("Редактирование не своего объявления")
    def update_foreign_ad(self, header):
        response = requests.get(Data.BASE_URL+Data.LISTING_URL, header)
        id_foreign_ad = response.json()['offers'][0]['id']
        response.json()['name'] = response.json()['offers'][0].get('name') * 2
        url = f'{Data.BASE_URL}{Data.UPDATE_AD_URL}{id_foreign_ad}'
        response = requests.patch(url,headers=header, data=response.json())
        return response

    @allure.step("Удаление объявления")
    def delete_ad(self, header):
        response = self.create_ad(Data.CREATE_AD_REQUEST_BODY, header)
        id_ad = response.json()['id']
        url = f'{Data.BASE_URL}{Data.DELETE_URL}{id_ad}'
        response = requests.delete(url, headers=header)
        return response

