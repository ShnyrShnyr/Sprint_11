import random
import pytest
from api_testing.data import Data
from api_testing.methods.user_methods import AuthUser


@pytest.fixture()
def take_access_token():
    response = AuthUser().auth_user(Data.USER_LOGIN_DATA)
    token = response.json()["token"]["access_token"]
    access_token = {'Authorization': f'Bearer {token}'}
    return access_token

@pytest.fixture()
def random_category_in_request_create_ad():
    Data.CREATE_AD_REQUEST_BODY['category'] = random.choice(Data.CATEGORY_LIST)
    return Data.CREATE_AD_REQUEST_BODY
