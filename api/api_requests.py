import requests
from api.api_endpoints import USER_SIGNUP_API_URL, DELETE_USER_API_URL
import allure

class ApiRequests:
    @allure.step('Выполняем регистрацию пользователя')
    def signup_user(self, user_data:dict) -> requests.Response:
        return requests.post(USER_SIGNUP_API_URL, data=user_data)

    @allure.step('Выполняем удаление пользователя')
    def delete_user(self, auth_headers) -> requests.Response:
        return requests.delete(DELETE_USER_API_URL, headers=auth_headers)
