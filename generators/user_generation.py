from faker import Faker
import random
import string
from api.api_requests import ApiRequests
import allure


class DataGenerator:
    def __init__(self):
        self.fake = Faker()

    def __get_random_str(self):
        letters = string.ascii_lowercase
        random_str = ''.join(random.choice(letters) for i in range(15))
        return random_str

    def __get_random_email(self) -> str:
        return f'{self.__get_random_str()}@{self.fake.free_email_domain()}'

    def __get_random_name(self) -> str:
        return self.fake.name()

    def __get_random_password(self) -> str:
        return self.fake.password()

    @allure.step('Создаем данные пользователя')
    def get_user_for_signup(self) -> dict:
        user_dict = {
            "email": self.__get_random_email(),
            "password": self.__get_random_password(),
            "name": self.__get_random_name()
        }
        return user_dict

class UserSignUp:
    def __init__ (self):
        self.user_data = DataGenerator().get_user_for_signup()
        self.api_client = ApiRequests()

    @allure.step('Регистрируем пользователя')
    def signup_user(self):
        response = self.api_client.signup_user(self.user_data)
        auth_token = response.json()["accessToken"]
        if response.status_code != 200:
            raise Exception(f"Sign up for new user failed: {response.status_code}, {response.json()}")
        else:
            self.user_data["access_token"] = auth_token
            return self.user_data
