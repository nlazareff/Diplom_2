import allure
import pytest

from api_methods.user_methods import UserMethods
from data import ExpectedErrors


class TestLoginUser:

    @allure.title('Успешная авторизация существующего пользователя')
    @allure.description(
        'API позволяет авторизоваться существующему пользователю: '
        'возвращает статус 200 OK, success=true, accessToken и refreshToken'
    )
    def test_login_user_success(self, user_create):
        user_data = user_create[0]

        login_response = UserMethods.login_user(user_data)
        assert login_response.status_code == 200, f"Expected status code 200, but got: {login_response.status_code}"
        
        response_body = login_response.json()

        success = response_body.get("success")
        assert success is True, f"Expected 'success': true, but got: {success!r}"

        access_token = response_body.get("accessToken")
        assert access_token, f"Expected non-empty 'accessToken' in response body, but got: {access_token!r}"

        refresh_token = response_body.get("refreshToken")
        assert refresh_token, f"Expected non-empty 'refreshToken' in response body, but got: {refresh_token!r}"

    @allure.title('Ошибка авторизации пользователя с неверным логином и/или паролем')
    @allure.description(
        'При попытке авторизации с неверным логином и/или паролем '
        'API возвращает статус 401 Unauthorized, success=false и сообщение об ошибке'
    )
    @pytest.mark.parametrize(
        'incorrect_data',
        [
            {'email': 'wrong_user567@mail.com'},
            {'password': 'wrong_password_687568'},
            {
                'email': 'wrong_user567@mail.com',
                'password': 'wrong_password_687568'
            }
        ],
        ids=[
            'wrong_email',
            'wrong_password',
            'wrong_email_and_password'
        ]
    )
    def test_login_user_with_invalid_credentials_error(self, user_create, incorrect_data):
        user_data = {**user_create[0], **incorrect_data}

        login_response = UserMethods.login_user(user_data)
        assert login_response.status_code == 401, f"Expected status code 401, but got: {login_response.status_code}"

        response_body = login_response.json()

        success = response_body.get("success")
        assert success is False, f"Expected 'success': false, but got: {success!r}"

        message = response_body.get("message")
        expected_message = ExpectedErrors.LOGIN_USER_INVALID_CREDENTIALS_ERROR

        assert message == expected_message, f"Expected '{expected_message}', but got: '{message}'"
