import pytest

from helpers import generate_random_user_data
from api_methods.user_methods import UserMethods


@pytest.fixture(scope="function")
def user():
    user_data = generate_random_user_data()
    response = UserMethods.create_user(user_data)
    
    access_token = None
    if response.status_code == 200:
        access_token = response.json().get('accessToken')
    
    yield user_data, response, access_token
    
    if access_token is not None:
        UserMethods.delete_user(access_token) 
