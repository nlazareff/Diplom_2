import allure
import requests

from urls import Urls


class UserMethods:

    @staticmethod
    @allure.step('Создать пользователя')
    def create_user(body):
        return requests.post(url=Urls.URL_USER_CREATE, json=body)
         
    @staticmethod
    @allure.step('Авторизовать существующего пользователя')
    def login_user(body):
        return requests.post(url=Urls.URL_USER_LOGIN, json=body)

    @staticmethod
    @allure.step('Удалить пользователя')
    def delete_user(access_token):
        headers = {'Authorization': access_token}
        return requests.delete(url=Urls.URL_USER_DELETE, headers=headers)
