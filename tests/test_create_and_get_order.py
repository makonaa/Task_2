import pytest
from helpers import OrderGenerator
from endpoint_executions import *
from response_schemas import ResponseSchemas
from pytest_schema import like_schema, exact_schema
import allure

class TestCreateOrder:
    @allure.title('Тест - зарегистрированный пользователь может создать заказ')
    @pytest.mark.parametrize('payload', [OrderGenerator().get_small_order(), OrderGenerator().get_full_order()], ids=['small_order', 'full_order'])
    def test_order_creation_with_auth_successful(self, auth_headers, payload):
        response = create_order(payload=payload, headers=auth_headers)
        response_body = response.json()
        assert response.status_code == 200 and response_body == like_schema(ResponseSchemas.ORDER_CREATION_SUCCESSFUL_SCHEMA)

    @allure.title('Тест - незарегистрированный пользователь может создать заказ')
    def test_order_creation_without_auth_successful(self, invalid_data):
        payload = OrderGenerator().get_small_order()
        response = create_order(payload=payload, headers=invalid_data.missing_auth)
        response_body = response.json()
        assert response.status_code == 200 and response_body == like_schema(ResponseSchemas.ORDER_CREATION_SUCCESSFUL_SCHEMA)

    @allure.title('Тест - нельзя создать заказ без ингредиентов, вернется ошибка')
    def test_order_creation_without_ingredients_returns_error(self, invalid_data, auth_headers):
        response = create_order(payload=invalid_data.missing_ingredients, headers=auth_headers)
        response_body = response.json()
        assert response.status_code == 400 and response_body == exact_schema(ResponseSchemas.ORDER_CREATION_WITHOUT_INGREDIENTS_FAILED_SCHEMA)

    @allure.title('Тест - нельзя создать заказ с неправильным хэшом продуктов, бэк упадет с 500-кой')
    def test_order_creation_with_incorrect_ingredient_hash_returns_error(self, invalid_data, auth_headers):
        response = create_order(payload=invalid_data.incorrect_ingredients_hash, headers=auth_headers)
        assert response.status_code == 500

class TestGetOrderForUser:
    @allure.title('Тест - зарегистрированный пользователь может получить список своих заказов')
    def test_get_orders_for_user_with_auth_successful(self, api_client, auth_headers):
        api_client.create_order_for_user(auth_headers)
        response = get_orders_for_user(auth_headers)
        response_body = response.json()
        assert response.status_code == 200 and response_body == like_schema(ResponseSchemas.GET_ORDERS_FOR_USER_SUCCESSFUL_SCHEMA)

    @allure.title('Тест - незарегистрированный пользователь может получить список своих заказов, вернется ошибка')
    def test_get_orders_for_user_without_auth_returns_error(self, api_client, invalid_data):
        response = get_orders_for_user(invalid_data.missing_auth)
        response_body = response.json()
        assert response.status_code == 401 and response_body == exact_schema(ResponseSchemas.NO_AUTH_FAILED_SCHEMA)
