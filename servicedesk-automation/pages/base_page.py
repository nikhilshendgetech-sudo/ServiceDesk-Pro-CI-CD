from urllib.parse import urlparse

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, value):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)

    def text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def exists(self, locator):
        return bool(self.driver.find_elements(*locator))

    def select_by_value(self, locator, value):
        Select(
            self.wait.until(
                EC.visibility_of_element_located(locator)
            )
        ).select_by_value(value)

    def select_by_visible_text(self, locator, value):
        Select(
            self.wait.until(
                EC.visibility_of_element_located(locator)
            )
        ).select_by_visible_text(value)

    def selected_value(self, locator):
        return self.wait.until(
            lambda driver: Select(
                driver.find_element(*locator)
            ).first_selected_option.get_attribute("value")
        )

    def select_by_visible_text(self, locator, value):
        Select(self.wait.until(EC.visibility_of_element_located(locator))).select_by_visible_text(value)

    def selected_value(self, locator):
        return Select(
            self.wait.until(EC.visibility_of_element_located(locator))
        ).first_selected_option.get_attribute("value")

    def wait_for_url_contains(self, value):
        self.wait.until(EC.url_contains(value))

    def wait_for_path(self, path):
        self.wait.until(lambda driver: urlparse(driver.current_url).path == path)

    def accept_alert(self):
        alert = self.wait.until(EC.alert_is_present())
        alert.accept()
