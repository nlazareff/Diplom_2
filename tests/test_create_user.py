import allure
import pytest

from api_methods.user_methods import UserMethods
from helpers import generate_random_user_data


class TestCreateUser:

    @allure.title('Проверка успешного создания пользователя')
    @allure.description('Тест на успешное создание уникального пользователя. Проверяет код ответа и тело ответа')
    def test_create_user_success(self):
        body = generate_random_user_data()
        response = UserMethods.create_user(body)
        access_token = response.json().get('accessToken')
        
        try:
            assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}"
            assert response.json()["success"] == True, f"Expected 'success': true, but got {response.json()["success"]}"
        finally:
            if access_token:
                UserMethods.delete_user(access_token)
        
    @allure.title('Проверка ошибки при создании пользователя с существующим логином')
    @allure.description(
        'Тест проверяет, что при создании пользователя с существующим логином, '
        'система выдает ошибку 403 "User already exists"'
    )
    def test_create_user_with_existing_login_error(self, user):
        user_data, *_ = user
        response_second = UserMethods.create_user(user_data)
        
        assert response_second.status_code == 403, f"Expected status code 403, but got {response_second.status_code}"
        assert response_second.json()["message"] == "User already exists", (
            f'Expected "User already exists", but got "{response_second.json()["message"]}"'
        )

    @allure.title('Проверка ошибки при создании пользователя с незаполненными обязательными полями')
    @allure.description(
        'Тест на ошибку регистрации пользователя без заполнения обязательных полей. '
        'Проверяет код ответа и тело ответа'
    )
    @pytest.mark.parametrize('empty_field', ['email', 'password', 'name'])
    def test_create_user_with_empty_required_fields_error(self, empty_field):
        body = generate_random_user_data()
        
        body[empty_field] = ''
        response = UserMethods.create_user(body)

        assert response.status_code == 403, f"Expected status code 403, but got {response.status_code}"
        assert response.json()["message"] == "Email, password and name are required fields", (
            f'Expected "Email, password and name are required fields", but got "{response.json()["message"]}"'
        )
