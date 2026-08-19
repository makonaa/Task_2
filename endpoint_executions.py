import requests
from endpoint_list import *
import allure

@allure.step('Регистрируем пользователя')
def user_signup(payload:dict) -> requests.Response:
    return requests.post(SIGNUP_USER_URL, data=payload)

@allure.step('Логиним пользователя')
def user_login(payload:dict) -> requests.Response:
    return requests.post(LOGIN_USER_URL, data=payload)

@allure.step('Удаляем пользователя')
def delete_user(headers:dict) -> requests.Response:
    return requests.delete(DELETE_USER_URL, headers=headers)

@allure.step('Меняем данные пользователя')
def edit_user_data(payload:dict, headers:dict) -> requests.Response:
    return requests.patch(EDIT_USER_DATA_URL, data=payload, headers=headers)

@allure.step('Создаем заказ для пользователя')
def create_order(payload:dict, headers:dict) -> requests.Response:
    return requests.post(CREATE_ORDER_URL, json=payload, headers=headers)

@allure.step('Получаем список текущих ингредиентов')
def get_ingredients() -> requests.Response:
    return requests.get(GET_INGREDIENTS_URL)

@allure.step('Получаем список заказов пользователя')
def get_orders_for_user(headers:dict) -> requests.Response:
    return requests.get(GET_ORDERS_BY_USER_URL, headers=headers)
