from api.api_requests import ApiRequests
from generators.browser_factory import BrowserFactory
from generators.user_generation import UserSignUp
from Urls import LOGIN_URL
import pytest
from pages.login_page import LoginPage
import allure


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    driver = BrowserFactory.get_driver(request.param)
    driver.browser_name = request.param
    driver.get(LOGIN_URL)
    yield driver
    driver.quit()

@pytest.fixture
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture
def api_client():
    return ApiRequests()

@pytest.fixture
def user(api_client):
    user_data = UserSignUp().signup_user()
    yield user_data
    auth_header = {
        "Authorization": f"{user_data['access_token']}"
    }
    try:
        response = api_client.delete_user(auth_header)
    except Exception as ex:
        message = f'Failed to delete user, error: {ex}'
        allure.attach(message, name='Error during cleanup', attachment_type=allure.attachment_type.TEXT)
    if response.status_code != 202:
        message = f'Failed to delete user, error: {response.status_code}, {response.text}'
        allure.attach(message, name='Error during cleanup', attachment_type=allure.attachment_type.TEXT)
