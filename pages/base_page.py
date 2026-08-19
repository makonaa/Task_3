from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from seletools.actions import drag_and_drop
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def get_href_value(self, element):
        return element.get_attribute('href')

    def scroll_element_into_view(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'end'});", element)

    def click_on_element(self, locator):
        self.driver.find_element(*locator).click()

    def send_keys_to_input(self, locator, keys):
        self.driver.find_element(*locator).send_keys(keys)

    def wait_for_element_to_disappear(self, locator):
        WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(locator))

    def wait_for_element_to_appear(self, locator):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))

    def is_element_visible(self, locator):
        return self.driver.find_element(*locator).is_displayed()

    def wait_for_element_to_be_clickable(self, locator):
        WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(locator))

    def wait_for_text_to_change(self, locator, text_1, text_2):
        WebDriverWait(self.driver, 5).until(lambda x: self.driver.find_element(*locator).text != text_2)
        try:
            WebDriverWait(self.driver, 5).until(lambda x: self.driver.find_element(*locator).text != text_1)
        except TimeoutException:
            WebDriverWait(self.driver, 5).until(lambda x: self.driver.find_element(*locator).text != text_2)

    def wait_for_text_to_appear(self, locator, text_to_get):
        WebDriverWait(self.driver, 5).until(lambda x: text_to_get in self.driver.find_element(*locator).text)

    def drag_and_drop_element(self, source_locator, target_locator):
        source_element = self.driver.find_element(*source_locator)
        target_element = self.driver.find_element(*target_locator)
        drag_and_drop(self.driver, source_element, target_element)

    def get_text_from_element(self, locator):
        element_text = self.driver.find_element(*locator).text
        return element_text

    def get_current_url(self):
        return self.driver.current_url
