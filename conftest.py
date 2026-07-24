import pytest

from helpers import generate_random_user_data
from api_methods.user_methods import UserMethods


@pytest.fixture(scope="function")
def user_cleanup():
    access_tokens = []

    yield access_tokens

    for access_token in access_tokens:
        try:
            UserMethods.delete_user(access_token)
        except Exception as e:
            print(f'User cleanup failed: {e}')

@pytest.fixture(scope="function")
def user_create(user_cleanup):
    user_data = generate_random_user_data()
    response = UserMethods.create_user(user_data)
    
    access_token = None

    if response.status_code == 200:
        access_token = response.json().get('accessToken')
        
        if access_token:
            user_cleanup.append(access_token)
        
    yield  user_data, response, access_token
