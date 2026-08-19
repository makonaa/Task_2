import pytest
from endpoint_executions import *
from response_schemas import ResponseSchemas
from pytest_schema import like_schema, exact_schema
import allure

class TestUserDataEdit:
    @allure.title('Тест - зарегистрированный пользователь может поменять свои данные')
    @pytest.mark.parametrize("data_to_edit, new_data",
                             [['name', 'new_name'], ['email', 'new@email.com'], ['password', 'new_pass']],
                             ids=['edited_name', 'edited_email', 'edited_password'])
    def test_user_data_edit_with_auth_successful(self, data_to_edit, new_data, auth_headers, data_generator):
        new_data = f'{data_generator.get_random_str()}{new_data}'
        payload = {
            data_to_edit: new_data
        }
        response = edit_user_data(payload=payload, headers=auth_headers)
        response_body = response.json()
        assert response.status_code == 200 and response_body == like_schema(ResponseSchemas.USER_DATA_EDIT_SUCCESSFUL_SCHEMA)

    @allure.title('Тест - незарегистрированный пользователь не может поменять свои данные, вернется ошибка')
    @pytest.mark.parametrize("data_to_edit, new_data",
                             [['name', 'new_name'], ['email', 'new@email.com'], ['password', 'new_pass']],
                             ids=['no_auth_edited_name', 'no_auth_edited_email', 'no_auth_edited_password'])
    def test_user_data_edit_without_auth_returns_error(self, invalid_data, data_to_edit, new_data, data_generator):
        new_data = f'{data_generator.get_random_str()}{new_data}'
        payload = {
            data_to_edit: new_data
        }
        response = edit_user_data(payload=payload, headers=invalid_data.missing_auth)
        response_body = response.json()
        assert response.status_code == 401 and response_body == exact_schema(ResponseSchemas.NO_AUTH_FAILED_SCHEMA)
