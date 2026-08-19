from faker import Faker
import random
import string
from endpoint_executions import get_ingredients
from custom_exceptions import FailedToFetchIngredients
import allure

class DataGenerator:
    def __init__(self):
        self.fake = Faker()

    def get_random_str(self):
        letters = string.ascii_lowercase
        random_str = ''.join(random.choice(letters) for i in range(15))
        return random_str

    def get_random_email(self) -> str:
        return f'{self.get_random_str()}@{self.fake.free_email_domain()}'

    def get_random_name(self) -> str:
        return self.fake.name()

    def get_random_password(self) -> str:
        return self.fake.password()

    @allure.step('Создаем данные пользователя для регистрации')
    def get_user_for_signup(self) -> dict:
        payload = {
            "email": self.get_random_email(),
            "password": self.get_random_password(),
            "name": self.get_random_name()
        }
        return payload

class OrderGenerator:
    def __init__(self):
        self.ingredients = []
        self.buns, self.sauces, self.fillings = self.fetch_ingredients()

    @allure.step('Создаем словарь текущих ингредиентов')
    def fetch_ingredients(self):
        response = get_ingredients()
        if response.status_code != 200:
            raise FailedToFetchIngredients(
                f'Failed to fetch ingredients with following error: {response.status_code}, {response.text}'
            )
        ingredients_data = response.json()["data"]
        buns = {item["name"]: item["_id"] for item in ingredients_data if item["type"] == "bun"}
        sauces = {item["name"]: item["_id"] for item in ingredients_data if item["type"] == "sauce"}
        fillings = {item["name"]: item["_id"] for item in ingredients_data if item["type"] == "main"}
        return buns, sauces, fillings

    @allure.step('Добавляем рандомную булочку в заказ')
    def add_random_bun(self):
        bun = random.choice(list(self.buns.values()))
        self.ingredients.append(bun)

    @allure.step('Добавляем рандомные соусы в заказ')
    def add_some_random_sauce(self, n:int):
        for i in range(n):
            sauce = random.choice(list(self.sauces.values()))
            self.ingredients.append(sauce)

    @allure.step('Добавляем все соусы в заказ')
    def add_all_sauces(self):
        for sauce_name, sauce_hash in self.sauces.items():
            self.ingredients.append(sauce_hash)

    @allure.step('Добавляем рандомные начинки в заказ')
    def add_some_random_filling(self, n:int):
        for i in range(n):
            filling = random.choice(list(self.fillings.values()))
            self.ingredients.append(filling)

    @allure.step('Добавляем все начинки в заказ')
    def add_all_fillings(self):
        for filling_name, filling_hash in self.fillings.items():
            self.ingredients.append(filling_hash)

    @allure.step('Создаем данные для маленького заказа')
    def get_small_order(self):
        self.add_some_random_sauce(1)
        self.add_some_random_filling(1)
        self.add_random_bun()
        payload = {
            "ingredients":self.ingredients
        }
        return payload

    @allure.step('Создаем данные для заказа со всеми ингредиентами')
    def get_full_order(self):
        self.add_all_sauces()
        self.add_all_fillings()
        self.add_random_bun()
        payload = {
            "ingredients": self.ingredients
        }
        return payload
