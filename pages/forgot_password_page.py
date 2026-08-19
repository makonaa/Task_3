from locators.forgot_password_page_locators import ForgotPasswordPageLocators
from pages.base_page import BasePage
from pages.reset_password_page import ResetPasswordPage
import allure


class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = ForgotPasswordPageLocators()

    @allure.step('Ожидаем загрузки страницы "Забыли пароль?"')
    def wait_for_forgot_password_page_to_load(self):
        self.wait_for_element_to_disappear(self.locators.FORGOT_PASSWORD_LOADER_LOCATOR)
        self.wait_for_element_to_appear(self.locators.RECOVER_PASSWORD_HEADER_LOCATOR)

    @allure.step('Заполняем поле почты')
    def fill_email_field(self, email):
        self.send_keys_to_input(self.locators.EMAIL_INPUT_LOCATOR, email)

    @allure.step('Кликаем на кнопку восстановление пароля')
    def click_on_recover_password_button(self):
        self.click_on_element(self.locators.RECOVER_PASSWORD_BUTTON_LOCATOR)

    @allure.step('Ожидаем редиректа со страницы "Забыли пароль?"')
    def wait_for_redirect_from_forgot_password_page(self):
        self.wait_for_element_to_disappear(self.locators.RECOVER_PASSWORD_BUTTON_LOCATOR)

    @allure.step('Проходим полный флоу восстановления пароля')
    def recover_password_flow(self, email):
        self.wait_for_forgot_password_page_to_load()
        self.fill_email_field(email)
        self.click_on_recover_password_button()
        self.wait_for_redirect_from_forgot_password_page()
        return ResetPasswordPage(self.driver)
