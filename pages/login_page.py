from pages.forgot_password_page import ForgotPasswordPage
from pages.order_feed_page import OrderFeedPage
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage
from pages.main_page import MainPage
import allure

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = LoginPageLocators()

    @allure.step('Ожидаем загрузки страницы логина')
    def wait_for_login_page_to_load(self):
        self.wait_for_element_to_disappear(self.locators.LOGIN_PAGE_LOADER_LOCATOR)

    @allure.step('Заполняем поле почты')
    def fill_email_field(self, email:str):
        self.send_keys_to_input(self.locators.EMAIL_INPUT_LOCATOR, email)

    @allure.step('Заполняем поле пароля')
    def fill_password_field(self, password:str):
        self.send_keys_to_input(self.locators.PASSWORD_INPUT_LOCATOR, password)

    @allure.step('Кликаем на кнопку логина')
    def click_on_login_button(self):
        self.click_on_element(self.locators.LOGIN_BUTTON_LOCATOR)

    @allure.step('Ожидаем редиректа со страницы логина')
    def wait_for_redirect_from_login_page(self):
        self.wait_for_element_to_disappear(self.locators.LOGIN_PAGE_HEADER)

    @allure.step('Кликаем на кнопку Конструктор')
    def click_on_builder_button(self):
        self.click_on_element(self.locators.BUILDER_BUTTON_LOCATOR)
        return MainPage(self.driver)

    @allure.step('Кликаем на кнопку Лента Заказов')
    def click_on_order_feed_button(self):
        self.click_on_element(self.locators.ORDER_FEED_LOCATOR)
        return OrderFeedPage(self.driver)

    @allure.step('Кликаем на кнопку "Забыли пароль?"')
    def click_on_forgot_password_button(self):
        self.wait_for_login_page_to_load()
        self.click_on_element(self.locators.FORGOT_PASSWORD_LOCATOR)
        self.wait_for_redirect_from_login_page()
        return ForgotPasswordPage(self.driver)

    @allure.step('Проходим полный флоу логина')
    def user_login_flow(self, email:str, password:str):
        self.wait_for_login_page_to_load()
        self.fill_email_field(email)
        self.fill_password_field(password)
        self.click_on_login_button()
        self.wait_for_redirect_from_login_page()
        return MainPage(self.driver)
