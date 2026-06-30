import allure
import pytest

from api_methods.user_methods import UserMethods


class TestLoginUser:

    @allure.title('Проверка успешной авторизации существующего пользователя')
    @allure.description('Тест на успешный вход под существующим пользователем. Проверяет код ответа и тела ответа')
    def test_login_user_success(self, user_create):
        user_data, *_ = user_create
        response_second = UserMethods.login_user(user_data)

        assert response_second.status_code == 200, f'Expected status code 200, but got {response_second.status_code}'
        assert response_second.json()["success"] is True, (
            f'Expected "success": true, but got {response_second.json()["success"]}'
        )

    @allure.title('Проверка ошибки авторизации пользователя с неверным логином и паролем')
    @allure.description(
        'Тест на ошибку авторизации пользователя, если неправильно указать логин, пароль или логин и пароль. '
        'Проверяет код ответа и тело ответа'
    )
    @pytest.mark.parametrize('incorrect_data', [
        {'email': 'wrong_user567@mail.com'},              
        {'password': 'wrong_password_687568'},
        {'email': 'wrong_user567@mail.com', 'password': 'wrong_password_687568'}
        ], ids=['wrong_email', 'wrong_password', 'wrong_email_and_password'])
    def test_login_user_with_wrong_email_and_password_error(self, user_create, incorrect_data):
        user_data, *_ = user_create
        user_data.update(incorrect_data)
        response = UserMethods.login_user(user_data)

        assert response.status_code == 401, f"Expected status code 401, but got {response.status_code}"
        assert response.json()["message"] == "email or password are incorrect", (
            f'Expected "email or password are incorrect", but got "{response.json()["message"]}"'
        )
