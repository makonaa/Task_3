from Urls import FORGOT_PASSWORD_URL, RESET_PASSWORD_URL
import allure


class TestPasswordResetPage:
    @allure.title('Тест - редирект на страницу Забыли Пароль?')
    def test_redirect_to_forgot_password_page_successful(self, login_page):
        login_page.wait_for_login_page_to_load()
        forgot_password_page = login_page.click_on_forgot_password_button()
        assert FORGOT_PASSWORD_URL == forgot_password_page.get_current_url()

    @allure.title('Тест - редирект на страницу восстановления пароля')
    def test_redirect_to_reset_password_page_successful(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        forgot_password_page = login_page.click_on_forgot_password_button()
        reset_password_page = forgot_password_page.recover_password_flow(user["email"])
        assert RESET_PASSWORD_URL == reset_password_page.get_current_url()

    @allure.title('Тест - клик по кнопке скрытия/показа пароля выводит поле в фокус')
    def test_show_hide_button_puts_password_field_in_focus(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        forgot_password_page = login_page.click_on_forgot_password_button()
        reset_password_page = forgot_password_page.recover_password_flow(user["email"])
        reset_password_page.wait_for_reset_password_page_to_load()
        reset_password_page.click_on_show_hide_password()
        assert reset_password_page.is_password_field_in_focus()
