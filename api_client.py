from helpers import DataGenerator, OrderGenerator
from endpoint_executions import *
from custom_exceptions import *
import allure


class ApiClient:
    def __init__(self):
        self.data_generator = DataGenerator()

    @allure.step('Получаем auth токен')
    def get_auth_token(self):
        user = self.data_generator.get_user_for_signup()
        response = user_signup(user)
        return response.json()['accessToken']

    @allure.step('Регистрируем пользователя и возращаем его данные для регистрации')
    def signup_user_and_return_user_data(self):
        user = self.data_generator.get_user_for_signup()
        response = user_signup(user)
        if response.status_code != 200:
            raise FailedToSignupNewUser(
                "Failed to sign up new user"
                f'Error code: {response.status_code}, payload: {response.text}'
            )
        return user

    @allure.step('Регистрируем пользователя и возращаем его данные для логина')
    def get_user_data_for_login(self):
        user = self.signup_user_and_return_user_data()
        del user['name']
        return user

    @allure.step('Создаем заказ для юзера')
    def create_order_for_user(self, auth_headers):
        payload = OrderGenerator().get_small_order()
        response = create_order(payload=payload, headers=auth_headers)
        if response.status_code != 200:
            raise FailedToCreateAnOrder(
                "Failed to create order"
                f'Error code: {response.status_code}, payload: {response.text}'
            )
        