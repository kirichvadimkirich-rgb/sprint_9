import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def _click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def _send_keys(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def _get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def _is_displayed(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False

    def _wait_for_url(self, expected_part):
        self.wait.until(lambda d: expected_part in d.current_url)
    
    @staticmethod
    @allure.step("Форматирование локатора: подстановка '{text}'")
    def _format_locator(locator, text):
        by, value = locator
        return (by, value.format(text))
    
    def _wait_for_presence(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))
    