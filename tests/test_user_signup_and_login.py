from endpoint_executions import *
import pytest
from response_schemas import ResponseSchemas
from pytest_schema import like_schema, exact_schema
import allure

class TestUserSignUp:
    @allure.title('Тест - пользователь может зарегистрироваться')
    def test_user_signup_successful(self, signup_login_user_clean_up, data_generator):
        user = data_generator.get_user_for_signup()
        response = user_signup(user)
        response_body = response.json()
        signup_login_user_clean_up.append(response_body)
        assert response.status_code == 200 and response_body == like_schema(ResponseSchemas.SIGNUP_LOGIN_SUCCESSFUL_SCHEMA)

    @allure.title('Тест - пользователь не может повторно зарегистрироваться, вернется ошибка')
    def test_user_repeated_signup_returns_error(self, api_client, get_user_data_for_error_tests):
        user = api_client.signup_user_and_return_user_data()
        get_user_data_for_error_tests.append(user)
        response = user_signup(user)
        response_body = response.json()
        assert response.status_code == 403 and response_body == exact_schema(ResponseSchemas.REPEATED_SIGNUP_FAILED_SCHEMA)

    @allure.title('Тест - пользователь не может зарегистрироваться с отсутствующими данными, вернется ошибка')
    @pytest.mark.parametrize("missing_data", ["email", "password", "name"], ids=['missing_email', 'missing_password', 'missing_name'])
    def test_user_signup_with_missing_data_returns_error(self, missing_data, data_generator):
        user = data_generator.get_user_for_signup()
        del user[missing_data]
        response = user_signup(user)
        response_body = response.json()
        assert response.status_code == 403 and response_body == exact_schema(ResponseSchemas.SIGNUP_WITH_MISSING_DATA_FAILED_SCHEMA)

class TestUserLogin:
    @allure.title('Тест - зарегистрированный пользователь может залогиниться')
    def test_user_login_successful(self, api_client, signup_login_user_clean_up):
        user = api_client.get_user_data_for_login()
        response = user_login(user)
        response_body = response.json()
        signup_login_user_clean_up.append(response_body)
        assert response.status_code == 200 and response_body == like_schema(ResponseSchemas.SIGNUP_LOGIN_SUCCESSFUL_SCHEMA)

    @allure.title('Тест - зарегистрированный пользователь не может залогиниться, если данные неверные, вернется ошибка')
    @pytest.mark.parametrize("incorrect_data", ["email", "password"], ids=['incorrect_email', 'incorrect_password'])
    def test_user_login_with_incorrect_data_returns_error(self, api_client, incorrect_data, get_user_data_for_error_tests):
        user = api_client.get_user_data_for_login()
        get_user_data_for_error_tests.append(user.copy())
        user[incorrect_data] += '1'
        response = user_login(user)
        response_body = response.json()
        assert response.status_code == 401 and response_body == exact_schema(ResponseSchemas.LOGIN_WITH_INCORRECT_DATA_FAILED_SCHEMA)
