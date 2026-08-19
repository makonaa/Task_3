from Urls import ORDER_FEED_URL
import allure


class TestOrderFeedPage:
    @allure.title('Тест - редирект на страницу Лента Заказов')
    def test_redirect_to_order_feed_page(self, login_page):
        login_page.wait_for_login_page_to_load()
        order_feed_page = login_page.click_on_order_feed_button()
        order_feed_page.wait_for_order_feed_page_to_load()
        assert ORDER_FEED_URL == order_feed_page.get_current_url()

    @allure.title('Тест - клик по заказу открывает поп-ап')
    def test_click_on_order_opens_info_popup(self, login_page):
        login_page.wait_for_login_page_to_load()
        order_feed_page = login_page.click_on_order_feed_button()
        order_feed_page.wait_for_order_feed_page_to_load()
        order_feed_page.click_on_order_card()
        order_feed_page.wait_for_order_info_popup_to_load()
        assert order_feed_page.is_order_info_popup_open()

    @allure.title('Тест - заказы аккаунта присутствуют на странице Лента Заказов')
    def test_account_orders_are_present_on_feed_page(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.user_login_flow(email=user["email"], password=user["password"])
        main_page.create_order_and_confirm()
        main_page.close_confirmation_popup()
        main_page.create_order_and_confirm()
        main_page.close_confirmation_popup()
        account_page = main_page.click_on_account_button()
        account_page.open_order_history_page()
        account_orders = account_page.get_ids_of_all_account_orders()
        order_feed_page = account_page.click_on_order_feed_button()
        order_feed_page.wait_for_order_feed_page_to_load()
        feed_orders = order_feed_page.get_ids_of_all_feed_orders()
        assert all(order in feed_orders for order in account_orders)

    @allure.title('Тест - общее число заказов увеличивается при создании заказа')
    def test_total_order_count_increases_after_order_is_placed(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.user_login_flow(email=user["email"], password=user["password"])
        order_feed_page = main_page.click_on_order_feed_button()
        order_feed_page.wait_for_order_feed_page_to_load()
        total_before = order_feed_page.get_total_order_count()
        main_page = order_feed_page.click_on_builder_button()
        main_page.create_order_and_confirm()
        main_page.close_confirmation_popup()
        order_feed_page = main_page.click_on_order_feed_button()
        order_feed_page.wait_for_order_feed_page_to_load()
        new_total = order_feed_page.get_total_order_count()
        assert new_total > total_before

    @allure.title('Тест - число заказов за сегодня увеличивается при создании заказа')
    def test_today_order_count_increases_after_order_is_placed(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.user_login_flow(email=user["email"], password=user["password"])
        order_feed_page = main_page.click_on_order_feed_button()
        order_feed_page.wait_for_order_feed_page_to_load()
        total_before = order_feed_page.get_today_order_count()
        main_page = order_feed_page.click_on_builder_button()
        main_page.create_order_and_confirm()
        main_page.close_confirmation_popup()
        order_feed_page = main_page.click_on_order_feed_button()
        order_feed_page.wait_for_order_feed_page_to_load()
        new_total = order_feed_page.get_today_order_count()
        assert new_total > total_before

    @allure.title('Тест - номер созданного заказа отображается в секции текущих заказов')
    def test_placed_order_appears_in_progress_section(self, login_page, user):
        login_page.wait_for_login_page_to_load()
        main_page = login_page.user_login_flow(email=user["email"], password=user["password"])
        main_page.create_order_and_confirm()
        order_number = main_page.get_order_number_and_close_popup()
        order_feed_page = main_page.click_on_order_feed_button()
        assert order_feed_page.is_order_in_progress(order_number)
