from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators, IngredientLocators
import random
import allure


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators()
        self.ingredient_locators = IngredientLocators()

    @allure.step('Ожидаем загрузки главной страницы')
    def wait_for_main_page_to_load(self):
        self.wait_for_element_to_disappear(self.locators.MAIN_PAGE_LOADER_LOCATOR)

    @allure.step('Кликаем на кнопку Личный Кабинет')
    def click_on_account_button(self):
        from pages.account_page import AccountPage
        self.wait_for_main_page_to_load()
        self.click_on_element(self.locators.ACCOUNT_BUTTON_LOCATOR)
        return AccountPage(self.driver)

    @allure.step('Кликаем на кнопку Лента Заказов')
    def click_on_order_feed_button(self):
        from pages.order_feed_page import OrderFeedPage
        self.wait_for_main_page_to_load()
        self.click_on_element(self.locators.ORDER_FEED_LOCATOR)
        return OrderFeedPage(self.driver)

    @allure.step('Получаем рандомный ингредиент')
    def get_random_ingredient(self):
        return random.choice(self.ingredient_locators.ALL_INGREDIENT_LOCATORS)

    @allure.step('Скроллим до рандомного переданного ингредиента')
    def scroll_to_random_ingredient_image(self, random_ingredient):
        self.scroll_element_into_view(random_ingredient)
        self.wait_for_element_to_be_clickable(random_ingredient)
        return random_ingredient

    @allure.step('Кликаем на картинку рандомного переданного ингредиента')
    def click_on_random_ingredient_image(self, random_ingredient):
        self.click_on_element(random_ingredient)

    @allure.step('Кликаем на картинку ингредиента')
    def click_on_ingredient_image(self, locator):
        self.click_on_element(locator)

    @allure.step('Скроллим до ингредиента')
    def scroll_ingredient_into_view(self, locator):
        self.scroll_element_into_view(locator)
        self.wait_for_element_to_be_clickable(locator)

    @allure.step('Ожидаем открытия информационного поп-апа')
    def wait_for_ingredient_popup_to_open(self):
        self.wait_for_element_to_appear(self.locators.INGREDIENT_DETAILS_HEADER_LOCATOR)

    @allure.step('Првоеряем, что информационный поп-ап открыт')
    def is_ingredient_popup_open(self):
        return self.is_element_visible(self.locators.INGREDIENT_DETAILS_HEADER_LOCATOR)

    @allure.step('Кликаем на кнопку закрытия поп-апа ингредиента')
    def click_on_ingredient_x_button(self):
        self.click_on_element(self.locators.INGREDIENT_X_BUTTON_LOCATOR)

    @allure.step('Ожидаем закрытие информационного поп-апа')
    def wait_for_ingredient_popup_to_close(self):
        self.wait_for_element_to_disappear(self.locators.INGREDIENT_DETAILS_HEADER_LOCATOR)

    @allure.step('Получаем рандомную булочку')
    def get_random_bun(self):
        return random.choice(self.ingredient_locators.BUNS_LOCATORS)

    @allure.step('Получаем рандомный соус')
    def get_random_sauce(self):
        return random.choice(self.ingredient_locators.SAUCES_LOCATORS)

    @allure.step('Получаем рандомную начинку')
    def get_random_filling(self):
        return random.choice(self.ingredient_locators.FILLINGS_LOCATORS)

    @allure.step('Кликаем на кнопку Оформить')
    def click_on_order_button(self):
        self.click_on_element(self.locators.CREATE_ORDER_BUTTON_LOCATOR)

    @allure.step('Ожидаем прогрузки поп-апа с подтверждением заказа')
    def wait_for_order_confirmation_popup_to_load(self):
        self.wait_for_element_to_appear(self.locators.ORDER_CONFIRMATION_POPUP_TEXT_LOCATOR)
        old_number = self.get_text_from_element(self.locators.ORDER_NUMBER_LOCATOR)
        self.wait_for_text_to_change(locator=self.locators.ORDER_NUMBER_LOCATOR, text_1=old_number, text_2="9999")

    @allure.step('Проверяем, что поп-ап с подтверждением заказа открыт')
    def is_order_confirmation_popup_open(self):
        return self.is_element_visible(self.locators.ORDER_CONFIRMATION_POPUP_TEXT_LOCATOR)

    @allure.step('Ожидаем закрытия поп-апа с подтверждением заказа')
    def wait_for_confirmation_popup_to_close(self):
        self.wait_for_element_to_disappear(self.locators.ORDER_CONFIRMATION_POPUP_TEXT_LOCATOR)

    @allure.step('Кликаем на кнопку закрытия поп-апа с подтверждением заказа')
    def click_on_confirmation_popup_x_button(self):
        self.click_on_element(self.locators.CONFIRMATION_POPUP_X_BUTTON_LOCATOR)

    @allure.step('Получаем номер заказа')
    def get_order_number(self):
        return self.get_text_from_element(self.locators.ORDER_NUMBER_LOCATOR)

    @allure.step('Создаем заказа и подтверждаем его')
    def create_order_and_confirm(self):
        self.wait_for_main_page_to_load()
        bun = self.get_random_bun()
        sauce = self.get_random_sauce()
        filling = self.get_random_filling()
        self.add_ingredient_to_order(bun)
        self.add_ingredient_to_order(sauce)
        self.add_ingredient_to_order(filling)
        self.click_on_order_button()
        self.wait_for_order_confirmation_popup_to_load()

    @allure.step('Закрываем поп-ап подтверждающий заказ')
    def close_confirmation_popup(self):
        self.wait_for_main_page_to_load()
        self.click_on_confirmation_popup_x_button()
        self.wait_for_confirmation_popup_to_close()

    @allure.step('Получаем номер заказа и закрываем поп-ап подтверждающий заказ')
    def get_order_number_and_close_popup(self):
        order_number = self.get_order_number()
        self.close_confirmation_popup()
        return order_number

    @allure.step('Добавляем ингредиент в заказ')
    def add_ingredient_to_order(self, locator):
        self.scroll_to_random_ingredient_image(locator)
        self.drag_and_drop_element(source_locator= locator, target_locator= self.locators.ORDER_LOCATOR)

    @allure.step('Открываем информационный поп-ап ингредиента')
    def open_ingredient_info_popup(self, locator):
        self.scroll_ingredient_into_view(locator)
        self.click_on_ingredient_image(locator)
        self.wait_for_ingredient_popup_to_open()

    @allure.step('Открываем информационный поп-ап рандомного ингредиента')
    def open_random_ingredient_info_popup(self):
        random_ingredient = self.get_random_ingredient()
        self.scroll_to_random_ingredient_image(random_ingredient)
        self.click_on_random_ingredient_image(random_ingredient)
        self.wait_for_ingredient_popup_to_open()

    @allure.step('Получаем текущий счетчик ингредиента')
    def get_ingredient_counter_value(self, ingredient_locator):
        counter_locator = self.ingredient_locators.get_counter_locator(ingredient_locator)
        counter_value = int(self.get_text_from_element(counter_locator))
        return counter_value

    @allure.step('Закрываем информационный поп-ап ингредиента')
    def close_ingredient_info_popup(self):
        self.click_on_ingredient_x_button()
        self.wait_for_ingredient_popup_to_close()
