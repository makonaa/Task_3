from locators.account_page_locators import AccountPageLocators
from pages.base_page import BasePage
from Urls import ORDER_HISTORY_URL
import allure


class AccountPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = AccountPageLocators

    @allure.step('Ожидаем загрузки страницы аккаунта пользователя')
    def wait_for_account_page_to_load(self):
        self.wait_for_element_to_appear(self.locators.PROFILE_BUTTON_LOCATOR)

    @allure.step('Кликаем на кнопку истории заказов пользователя')
    def click_on_order_history_button(self):
        self.click_on_element(self.locators.ORDER_HISTORY_BUTTON_LOCATOR)

    @allure.step('Ожидаем загрузки страницы истории заказов пользователя')
    def wait_for_order_history_page_load(self):
        self.wait_for_element_to_disappear(self.locators.ORDER_DOWNLOADING_PLACEHOLDER)

    @allure.step('Кликаем на кнопку логаута пользователя')
    def click_on_log_out_button(self):
        self.click_on_element(self.locators.LOG_OUT_BUTTON)

    @allure.step('Ожидаем редиректа со страницы аккаунта пользователя')
    def wait_for_redirect_from_account_page(self):
        self.wait_for_element_to_disappear(self.locators.PROFILE_BUTTON_LOCATOR)

    @allure.step('Открываем страницу истории заказов пользователя')
    def open_order_history_page(self):
        self.wait_for_account_page_to_load()
        self.click_on_order_history_button()
        self.wait_for_order_history_page_load()

    @allure.step('Открываем страницу истории всех заказов сервиса')
    def click_on_order_feed_button(self):
        from pages.order_feed_page import OrderFeedPage
        self.click_on_element(self.locators.ORDER_FEED_LOCATOR)
        return OrderFeedPage(self.driver)

    @allure.step('Получаем ID всех заказов пользователя')
    def get_ids_of_all_account_orders(self):
        account_orders_id = []
        items = self.find_elements(AccountPageLocators.ALL_ACCOUNT_HISTORY_ORDERS_LOCATOR)
        for item in items:
            item_href = self.get_href_value(item)
            order_id = item_href.replace(ORDER_HISTORY_URL, '')
            account_orders_id.append(order_id)
        return account_orders_id

    @allure.step('Логаут из сервиса')
    def log_out_flow(self):
        self.wait_for_account_page_to_load()
        self.click_on_log_out_button()
        self.wait_for_redirect_from_account_page()
