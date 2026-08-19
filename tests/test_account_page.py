from Urls import ACCOUNT_PROFILE_URL, ORDER_HISTORY_URL, LOGIN_URL
import allure


class TestAccountPage:
    @allure.title('Тест - редирект на страницу аккаунта зарегистрированного пользователя')
    def test_redirect_to_account_profile_page(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.user_login_flow(email=user["email"], password=user["password"])
        account_page = main_page.click_on_account_button()
        account_page.wait_for_account_page_to_load()
        assert ACCOUNT_PROFILE_URL == account_page.get_current_url()

    @allure.title('Тест - редирект на страницу истории заказов зарегистрированного пользователя')
    def test_redirect_to_order_history_page(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.user_login_flow(email=user["email"], password=user["password"])
        account_page = main_page.click_on_account_button()
        account_page.open_order_history_page()
        assert ORDER_HISTORY_URL == account_page.get_current_url()

    @allure.title('Тест - логаут зарегистрированного пользователья')
    def test_user_logout_successful(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.user_login_flow(email=user["email"], password=user["password"])
        account_page = main_page.click_on_account_button()
        account_page.log_out_flow()
        login_page.wait_for_login_page_to_load()
        assert LOGIN_URL == login_page.get_current_url()
