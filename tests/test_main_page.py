from Urls import BASE_URL
import pytest
from locators.main_page_locators import IngredientLocators
import allure


class TestMainPage:
    @allure.title('Тест - редирект на главную страницу по кнопке Конструктор')
    def test_redirect_by_builder_button(self, login_page):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.click_on_builder_button()
        main_page.wait_for_main_page_to_load()
        assert BASE_URL == main_page.get_current_url()

    @allure.title('Тест - при клике по ингредиенту открывается информационный поп-ап')
    @pytest.mark.parametrize('locator', IngredientLocators.ALL_INGREDIENT_LOCATORS)
    def test_click_on_ingredient_opens_details_popup(self, login_page, locator):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.click_on_builder_button()
        main_page.wait_for_main_page_to_load()
        main_page.open_ingredient_info_popup(locator)
        assert main_page.is_ingredient_popup_open()

    @allure.title('Тест - кнопку Х закрывает информационный поп-ап ингредиента')
    def test_click_on_x_button_closes_ingredient_details_popup(self, login_page):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.click_on_builder_button()
        main_page.wait_for_main_page_to_load()
        main_page.open_random_ingredient_info_popup()
        main_page.close_ingredient_info_popup()
        assert not main_page.is_ingredient_popup_open()

    @allure.title('Тест - счетчик увеличивается при добавлении ингредиента в заказ')
    @pytest.mark.parametrize('locator', IngredientLocators.ALL_INGREDIENT_LOCATORS)
    def test_counter_increases_when_ingredient_is_added_to_order(self, login_page, locator):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.click_on_builder_button()
        main_page.wait_for_main_page_to_load()
        initial_counter_value = main_page.get_ingredient_counter_value(locator)
        main_page.add_ingredient_to_order(locator)
        final_counter_value = main_page.get_ingredient_counter_value(locator)
        assert final_counter_value > initial_counter_value

    @allure.title('Тест - зарегистрированный пользователь может создать заказ')
    def test_authorized_user_can_create_order(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.user_login_flow(email=user["email"], password=user["password"])
        main_page.create_order_and_confirm()
        assert main_page.is_order_confirmation_popup_open()
