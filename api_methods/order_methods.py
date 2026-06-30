import allure
import requests

from urls import Urls


class OrderMethods:

    @staticmethod
    @allure.step('Создать заказ')
    def create_order(body, access_token):
        headers = {'Authorization': access_token}
        return requests.post(url=Urls.URL_ORDERS_CREATE, json=body, headers=headers)
