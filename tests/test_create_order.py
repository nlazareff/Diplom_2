import allure
import pytest
import random

from api_methods.order_methods import OrderMethods
from data import ExpectedErrors, TestDataIngredients
from helpers import generate_random_order_data


class TestCreateOrder:

    @allure.title('Успешное создание заказа авторизованным пользователем')
    @allure.description(
        'API позволяет авторизованному пользователю создать заказ: '
        'возвращает статус 200 OK, success=true и данные созданного заказа'
    )
    def test_create_order_with_auth_success(self, user_create):
        *_, access_token = user_create
        order_data = generate_random_order_data()

        order_response = OrderMethods.create_order(order_data, access_token)
        assert order_response.status_code == 200, f"Expected status code 200, but got: {order_response.status_code}"

        response_body = order_response.json()

        success = response_body.get("success")
        assert success is True, f"Expected 'success': true, but got: {success!r}"

        order = response_body.get("order")
        assert order, f"Expected non-empty 'order' in response body, but got: {order!r}"

        order_number = order.get("number")
        assert order_number is not None, f"Expected 'order.number' in response body, but got: {order!r}"

    @allure.title('Ошибка при создании заказа неавторизованным пользователем')
    @allure.description(
        'При попытке создания заказа неавторизованным пользователем: '
        'API возвращает статус 401 Unauthorized, success=false и сообщение об ошибке'
    )
    def test_create_order_without_auth_error(self):
        order_data = generate_random_order_data()

        order_response = OrderMethods.create_order(order_data, access_token=None)
        assert order_response.status_code == 401, f"Expected status code 401, but got: {order_response.status_code}"

        response_body = order_response.json()

        success = response_body.get("success")
        assert success is False, f"Expected 'success': false, but got: {success!r}"

        message = response_body.get("message")
        expected_message = ExpectedErrors.CREATE_ORDER_WITHOUT_AUTH_ERROR

        assert message == expected_message, f"Expected '{expected_message}', but got: '{message}'"

    @allure.title('Успешное создание заказа с ингредиентами')
    @allure.description(
        'API позволяет создать заказ с разными комбинациями ингредиентов: '  
        'только булочки, булочки+соусы, булочки+начинки, полный набор. '
        'Возвращает статус 200 OK, success=true и данные созданного заказа'
    )
    @pytest.mark.parametrize(
        'ingredient_types',
        [
            ['BUNS'],
            ['BUNS', 'SAUCES'],
            ['BUNS', 'FILLINGS'],
            ['BUNS', 'SAUCES', 'FILLINGS']
        ],
        ids=[
            'only_bun',
            'bun_and_sauce',
            'bun_and_filling',
            'full_ingredients'
        ]
    )
    def test_create_order_with_different_ingredients_success(self, user_create, ingredient_types):
        *_, access_token = user_create

        ingredients = [random.choice(getattr(TestDataIngredients, ingredient_type)) for ingredient_type in ingredient_types]
        order_data = {"ingredients": ingredients}

        response_order = OrderMethods.create_order(order_data, access_token)
        assert response_order.status_code == 200, f"Expected status code 200, but got: {response_order.status_code}"

        response_body = response_order.json()

        success = response_body.get("success")
        assert success is True, f"Expected 'success': true, but got: {success!r}"

        order = response_body.get("order")
        assert order, f"Expected non-empty 'order' in response body, but got: {order!r}"

        order_name = response_body.get("name")
        assert order_name, f"Expected non-empty 'name' in response body, but got: {order_name!r}"

    @allure.title('Ошибка при создании заказа без ингредиентов')
    @allure.description(
        'При попытке создания заказа без добавления ингредиентов: '
        'API возвращает статус 400 Bad Request, success=false и сообщение об ошибке'
    )
    def test_create_order_without_ingredients_error(self, user_create):
        *_, access_token = user_create
        order_data = {"ingredients": []}

        order_response = OrderMethods.create_order(order_data, access_token)
        assert order_response.status_code == 400, f"Expected status code 400, but got: {order_response.status_code}"

        response_body = order_response.json()

        success = response_body.get("success")
        assert success is False, f"Expected 'success': false, but got: {success!r}"

        message = response_body.get("message")
        expected_message = ExpectedErrors.CREATE_ORDER_WITHOUT_INGREDIENTS_ERROR

        assert message == expected_message, f"Expected '{expected_message}', but got: '{message}'"

    @allure.title('Ошибка при создании заказа с неверным хешем ингредиентов')
    @allure.description(
        'При создании заказа с неверным хешем ингредиентов '
        'API возвращает статус 500 Internal Server Error, success=false и сообщение об ошибке'
    )
    @pytest.mark.parametrize('wrong_hash', TestDataIngredients.WRONG_INGREDIENT_HASHES)
    def test_create_order_with_wrong_ingredient_hashes_error(self, user_create, wrong_hash):
        *_, access_token = user_create
        order_data = {"ingredients": [wrong_hash]} 

        order_response = OrderMethods.create_order(order_data, access_token)
        assert order_response.status_code == 500, f"Expected status code 500, but got: {order_response.status_code} for hash: {wrong_hash}"
