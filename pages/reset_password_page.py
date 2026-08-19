from locators.reset_password_page_locators import ResetPasswordPageLocators
from pages.base_page import BasePage
import allure


class ResetPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = ResetPasswordPageLocators()

    @allure.step('Ожидаем загрузки страницы Восстановление Пароля')
    def wait_for_reset_password_page_to_load(self):
        self.wait_for_element_to_disappear(self.locators.RESET_PASSWORD_LOADER_LOCATOR)

    @allure.step('Кликаем на иконку скрытия/показа пароля')
    def click_on_show_hide_password(self):
        self.click_on_element(self.locators.SHOW_AND_HIDE_PASSWORD_FIELD)

    @allure.step('Проверяем в фокусе ли поле пароля')
    def is_password_field_in_focus(self):
        self.wait_for_element_to_appear(self.locators.PASSWORD_FIELD_IN_FOCUS_LOCATOR)
        return self.is_element_visible(self.locators.PASSWORD_FIELD_IN_FOCUS_LOCATOR)
