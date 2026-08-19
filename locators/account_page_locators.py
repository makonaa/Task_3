from selenium.webdriver.common.by import By

class AccountPageLocators:
    PROFILE_BUTTON_LOCATOR = (By.CSS_SELECTOR, 'a[href="/account/profile"]')
    ORDER_HISTORY_BUTTON_LOCATOR = (By.CSS_SELECTOR, 'a[href="/account/order-history"]')
    ALL_ACCOUNT_HISTORY_ORDERS_LOCATOR = (By.CSS_SELECTOR, 'li[class*="OrderHistory_listItem"] a')
    ORDER_DOWNLOADING_PLACEHOLDER = (By.XPATH, '//div[text()="Загрузка..."]')
    LOG_OUT_BUTTON = (By.XPATH, '//button[text()="Выход"]')
    ORDER_FEED_LOCATOR = (By.CSS_SELECTOR, 'a[href="/feed"]')
