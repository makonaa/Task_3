from locators.order_feed_page_locators import OrderFeedPageLocators
from pages.base_page import BasePage
from Urls import ORDER_FEED_URL
import allure


class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = OrderFeedPageLocators

    @allure.step('Ожидаем прогрузки страницы Ленты Заказов')
    def wait_for_order_feed_page_to_load(self):
        self.wait_for_element_to_appear(self.locators.ORDER_FEED_HEADER_LOCATOR)

    @allure.step('Кликаем на карточку заказа')
    def click_on_order_card(self):
        self.click_on_element(self.locators.ORDER_CARD_LOCATOR)

    @allure.step('Ожидаем открытия карточки заказа')
    def wait_for_order_info_popup_to_load(self):
        self.wait_for_element_to_appear(self.locators.ORDER_INFO_POPUP_TEXT_LOCATOR)

    @allure.step('Кликаем на кнопку Конструктор')
    def click_on_builder_button(self):
        from pages.main_page import MainPage
        self.click_on_element(self.locators.BUILDER_BUTTON_LOCATOR)
        return MainPage(self.driver)

    @allure.step('Проверяем, что карточка заказа открыта')
    def is_order_info_popup_open(self):
        return self.is_element_visible(self.locators.ORDER_INFO_POPUP_TEXT_LOCATOR)

    @allure.step('Получаем общее число заказов')
    def get_total_order_count(self):
        return self.get_text_from_element(self.locators.TOTAL_ORDER_COUNTER_LOCATOR)

    @allure.step('Получаем число заказов за сегодня')
    def get_today_order_count(self):
        return self.get_text_from_element(self.locators.TODAY_ORDER_COUNTER_LOCATOR)

    @allure.step('Получаем текущие заказы')
    def get_orders_in_progress(self):
        return self.get_text_from_element(self.locators.ORDERS_IN_PROGRESS)

    @allure.step('Ожидаем прогрузки списка текущих заказов')
    def wait_for_order_in_progress_to_load_new_order(self, order_number):
        self.wait_for_order_feed_page_to_load()
        self.wait_for_element_to_appear(self.locators.ORDERS_IN_PROGRESS)
        self.wait_for_text_to_appear(locator=self.locators.ORDERS_IN_PROGRESS, text_to_get=order_number)

    @allure.step('Проверяем наличие заказа в списке текущих')
    def is_order_in_progress(self, order_number):
        self.wait_for_order_in_progress_to_load_new_order(order_number)
        return order_number in self.get_orders_in_progress()

    @allure.step('Получаем ID всех заказов в Ленте Заказов')
    def get_ids_of_all_feed_orders(self):
        feed_orders_id = []
        items = self.find_elements(OrderFeedPageLocators.ALL_FEED_ORDERS)
        for item in items:
            item_href = self.get_href_value(item)
            order_id = item_href.replace(ORDER_FEED_URL, '')
            feed_orders_id.append(order_id)
        return feed_orders_id
