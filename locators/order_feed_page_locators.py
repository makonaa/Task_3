from selenium.webdriver.common.by import By

class OrderFeedPageLocators:
    ORDER_FEED_HEADER_LOCATOR = (By.XPATH, '//h1[text()="Лента заказов"]')
    ORDER_CARD_LOCATOR = (By.CSS_SELECTOR, 'a[class*="OrderHistory_link"]')
    ORDER_INFO_POPUP_TEXT_LOCATOR = (By.XPATH, '//p[text()="Cостав"]')
    BUILDER_BUTTON_LOCATOR = (By.XPATH, '//p[text()="Конструктор"]')
    TOTAL_ORDER_COUNTER_LOCATOR = (By.XPATH, '//p[text()="Выполнено за все время:"]/../p[@class="OrderFeed_number__2MbrQ text text_type_digits-large"]')
    TODAY_ORDER_COUNTER_LOCATOR = (By.XPATH, '//p[text()="Выполнено за сегодня:"]/../p[@class="OrderFeed_number__2MbrQ text text_type_digits-large"]')
    ORDERS_IN_PROGRESS = (By.CSS_SELECTOR, 'ul[class*="OrderFeed_orderListReady"] li')
    ALL_FEED_ORDERS = (By.CSS_SELECTOR, 'a[class*="OrderHistory_link"]')
