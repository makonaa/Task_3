from selenium.webdriver.common.by import By

class ResetPasswordPageLocators:
    RESET_PASSWORD_LOADER_LOCATOR = (By.CSS_SELECTOR, 'img[alt="loading animation"]')
    SHOW_AND_HIDE_PASSWORD_FIELD = (By.CSS_SELECTOR, '.input__icon svg')
    PASSWORD_FIELD_IN_FOCUS_LOCATOR = (By.CSS_SELECTOR, '.input_status_active')
