from selenium.webdriver.common.by import By

class ForgotPasswordPageLocators:
    FORGOT_PASSWORD_LOADER_LOCATOR = (By.CSS_SELECTOR, 'img[alt="loading animation"]')
    RECOVER_PASSWORD_HEADER_LOCATOR = (By.XPATH, '//h2[text()="Восстановление пароля"]')
    EMAIL_INPUT_LOCATOR = (By.CSS_SELECTOR, 'input[name="name"]')
    RECOVER_PASSWORD_BUTTON_LOCATOR = (By.XPATH, '//button[text()="Восстановить"]')
