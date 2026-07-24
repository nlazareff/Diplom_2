import allure
import pytest

from api_methods.user_methods import UserMethods
from data import ExpectedErrors
from helpers import generate_random_user_data


class TestCreateUser:

    @allure.title('Успешное создание уникального пользователя')
    @allure.description(
        'API корректно создает уникального пользователя: '
        'возвращает статус 200 OK, success=true, accessToken и refreshToken'
    )
    def test_create_user_success(self, user_cleanup):
        body = generate_random_user_data()

        response = UserMethods.create_user(body)
        assert response.status_code == 200, f"Expected status code 200, but got: {response.status_code}"
        
        response_body = response.json()

        success = response_body.get("success")
        assert success is True, f"Expected 'success': true, but got: {success!r}"

        access_token = response_body.get("accessToken")
        assert access_token, f"Expected non-empty 'accessToken' in response body, but got: {access_token!r}"

        refresh_token = response_body.get("refreshToken")
        assert refresh_token, f"Expected non-empty 'refreshToken' in response body, but got: {refresh_token!r}"

        user_cleanup.append(access_token)

    @allure.title('Ошибка при создании уже зарегистрированного пользователя')
    @allure.description(
        'При создании уже зарегистрированного пользователя '
        'API возвращает статус 403 Forbidden, success=false и сообщение об ошибке'
    )
    def test_create_existing_user_error(self, user_create):
        user_data, *_ = user_create

        duplicate_response = UserMethods.create_user(user_data)
        assert duplicate_response.status_code == 403, f"Expected status code 403, but got: {duplicate_response.status_code}"
        
        response_body = duplicate_response.json()

        success = response_body.get("success")
        assert success is False, f"Expected 'success': false, but got: {success!r}"

        message = response_body.get("message")
        expected_message = ExpectedErrors.CREATE_USER_EXISTS_ERROR

        assert message == expected_message, f"Expected '{expected_message}', but got: '{message}'"


    @allure.title('Ошибка при создании пользователя без обязательного поля')
    @allure.description(
        'При отсутствии обязательного поля (email, password, name) или передаче пустого значения '
        'API возвращает статус 403 Forbidden, success=false и сообщение об ошибке'
    )
    @pytest.mark.parametrize(
        'field',
        ['email', 'password', 'name'],
        ids=['email', 'password', 'name']
    )
    @pytest.mark.parametrize(
        'invalid_value',
        [None, ''],
        ids=['no_key', 'empty_string']
    )
    def test_create_user_invalid_required_field_error(self, field, invalid_value):
        body = generate_random_user_data()
        
        if invalid_value is None:
            body.pop(field, None)
        else:
            body[field] = invalid_value

        response = UserMethods.create_user(body)
        assert response.status_code == 403, f"Expected status code 403, but got {response.status_code}"
        
        response_body = response.json()

        success = response_body.get("success")
        assert success is False, f"Expected 'success': false, but got: {success!r}"

        message = response_body.get("message")
        expected_message = ExpectedErrors.CREATE_USER_REQUIRED_FIELDS_ERROR

        assert message == expected_message, f"Expected '{expected_message}', but got: '{message}'"
