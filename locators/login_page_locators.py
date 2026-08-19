from selenium.webdriver.common.by import By

class LoginPageLocators:
    LOGIN_PAGE_LOADER_LOCATOR = (By.CSS_SELECTOR, 'img[alt="loading animation"]')
    LOGIN_PAGE_HEADER = (By.XPATH, '//h2[text()="Вход"]')
    EMAIL_INPUT_LOCATOR = (By.CSS_SELECTOR, 'input[name="name"]')
    PASSWORD_INPUT_LOCATOR = (By.CSS_SELECTOR, 'input[type="password"]')
    LOGIN_BUTTON_LOCATOR = (By.CSS_SELECTOR, 'form button')
    FORGOT_PASSWORD_LOCATOR = (By.CSS_SELECTOR, 'a[href="/forgot-password"]')
    BUILDER_BUTTON_LOCATOR = (By.XPATH, '//p[text()="Конструктор"]')
    ORDER_FEED_LOCATOR = (By.CSS_SELECTOR, 'a[href="/feed"]')
