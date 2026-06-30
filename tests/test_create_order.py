import allure
import pytest
import random

from api_methods.order_methods import OrderMethods
from helpers import generate_random_order_data
from data import TestDataIngredients


class TestCreateOrder:

    @allure.title('Проверка успешного создания заказа с авторизацией')
    @allure.description('Тест на успешное создание заказа авторизованным пользователем. Проверяет код ответа и тело ответа')
    def test_create_order_with_auth_success(self, user_create):
        *_, access_token = user_create
        order_data = generate_random_order_data()
        response_order = OrderMethods.create_order(order_data, access_token)

        assert response_order.status_code == 200, f"Expected status code 200, but got {response_order.status_code}"
        assert "order" in response_order.json(), f"Response missing 'order'"

    @allure.title('Проверка ошибки при создании заказа без авторизации')
    @allure.description(
        'Тест проверяет, что при создании заказа неавторизованным пользователем, '
        'система выдает ошибку 401 "Unauthorized"'
    )
    def test_create_order_without_auth_error(self):
        order_data = generate_random_order_data()
        response_order = OrderMethods.create_order(order_data, None)

        assert response_order.status_code == 401, f"Expected status code 401, but got {response_order.status_code}"
        assert response_order.json()["message"] == "Unauthorized", (
            f'Expected "Unauthorized", but got "{response_order.json()["message"]}"'
        )

    @allure.title('Проверка успешного создания заказа с ингредиентами')
    @allure.description(
        'Тест проверяет успешное создание заказа с разными комбинациями ингредиентов. '
        'Проверяет код ответа и тело ответа'
        )
    @pytest.mark.parametrize('types', [
        ['BUNS'],
        ['BUNS', 'SAUCES'],
        ['BUNS', 'FILLINGS'],
        ['BUNS', 'SAUCES', 'FILLINGS']
        ], ids=['only_bun', 'bun_and_sauce', 'bun_and_filling', 'full_ingredients'])
    def test_create_order_with_different_ingredients_success(self, user_create, types):
        *_, access_token = user_create
        ingredients = [random.choice(getattr(TestDataIngredients, t)) for t in types]
        order_data = {"ingredients": ingredients}
        response_order = OrderMethods.create_order(order_data, access_token)
        
        assert response_order.status_code == 200, f"Expected status code 200, but got {response_order.status_code}"
        assert "order" in response_order.json(), f"Response missing 'order'"

    @allure.title('Проверка ошибки при создании заказа без ингредиентов')
    @allure.description(
        'Тест проверяет, что при создании заказа без добавления ингредиентов, '
        'система выдает ошибку 400 "Ingredient ids must be provided"'
    )
    def test_create_order_without_ingredients_error(self, user_create):
        *_, access_token = user_create
        order_data = {"ingredients": []}
        response_order = OrderMethods.create_order(order_data, access_token)

        assert response_order.status_code == 400, f"Expected status code 400, but got {response_order.status_code}"
        assert response_order.json()["message"] == "Ingredient ids must be provided", (
            f'Expected "Ingredient ids must be provided", but got "{response_order.json()["message"]}"'
        )

    @allure.title('Проверка ошибки при создании заказа с неверным хешем ингредиентов')
    @allure.description('Тест проверяет, что при создании заказа с неверным хешем ингредиентов, '
        'система выдает ошибку 500 Internal Server Error'
    )
    @pytest.mark.parametrize('wrong_hash', TestDataIngredients.WRONG_INGREDIENT_HASHES)
    def test_create_order_with_wrong_ingredient_hashes_error(self, user_create, wrong_hash):
        *_, access_token = user_create
        order_data = {"ingredients": [wrong_hash]} 
        response_order = OrderMethods.create_order(order_data, access_token)

        assert response_order.status_code == 500, (
            f"Expected 500, got {response_order.status_code} for hash: {wrong_hash}"
        )
