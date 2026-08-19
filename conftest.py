import pytest
from api_client import ApiClient
from data_for_tests import InvalidData
from endpoint_executions import *
import allure
from helpers import DataGenerator


@pytest.fixture
def api_client():
    return ApiClient()

@pytest.fixture
def data_generator():
    return DataGenerator()

@pytest.fixture
def invalid_data():
    return InvalidData()

@pytest.fixture
def auth_headers(api_client):
    token = api_client.get_auth_token()
    headers = {
        'Authorization': token
    }
    yield headers
    try:
        response = delete_user(headers=headers)
    except Exception as ex:
        message = f'Failed to delete user, error: {ex}'
        allure.attach(message, name='Error during cleanup', attachment_type=allure.attachment_type.TEXT)
    if response.status_code != 200:
        message = f'Failed to delete user, error: {response.status_code}, {response.text}'
        allure.attach(message, name='Error during cleanup', attachment_type=allure.attachment_type.TEXT)

@pytest.fixture
def get_user_data_for_error_tests(signup_login_user_clean_up):
    user = []
    yield user
    payload = user[0]
    if 'name' in payload:
        del payload['name']
    response = user_login(payload)
    signup_login_user_clean_up.append(response.json())

@pytest.fixture(scope="session")
def signup_login_user_clean_up():
    user_to_delete = []
    yield user_to_delete
    for user in user_to_delete:
        headers ={
            'Authorization': user['accessToken']
        }
        try:
            response = delete_user(headers = headers)
        except Exception as ex:
            message = f'Failed to delete user with email: {user["user"]["email"]}, error: {ex}'
            allure.attach(message, name='Error during cleanup', attachment_type=allure.attachment_type.TEXT)
        if response.status_code != 200:
            message = f'Failed to delete user, error: {response.status_code}, {response.text}'
            allure.attach(message, name='Error during cleanup', attachment_type=allure.attachment_type.TEXT)
