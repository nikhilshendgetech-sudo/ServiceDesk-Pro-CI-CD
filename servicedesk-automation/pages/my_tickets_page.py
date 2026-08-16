from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from .base_page import BasePage
from utilities.config import BASE_URL


class MyTicketsPage(BasePage):
    SEARCH = (By.ID, "ticket-search")
    STATUS = (By.ID, "status-filter")
    PRIORITY = (By.ID, "priority-filter")
    SORT = (By.ID, "sort")
    APPLY = (By.CSS_SELECTOR, ".filter-actions button[type='submit']")
    RESET = (By.CSS_SELECTOR, ".filter-actions a[href='/tickets']")
    ROWS = (By.CSS_SELECTOR, "#ticket-table tbody tr")
    NO_RESULTS = (By.CSS_SELECTOR, ".empty-state h3")
    VIEW_LINKS = (By.CSS_SELECTOR, "#ticket-table tbody td a[href*='/tickets/']")
    RESULT_COUNT = (By.CSS_SELECTOR, ".table-card .card-head .small")
    LOGOUT = (By.CSS_SELECTOR, "nav a[href='/logout']")

    def open(self):
        self.driver.set_page_load_timeout(15)

        try:
            self.driver.get(f"{BASE_URL}/tickets")
        except TimeoutException:
            pass

        self.wait.until(
            lambda driver: "/tickets" in driver.current_url
        )

        self.wait.until(
            lambda driver: (
                driver.find_elements(*self.ROWS)
                or driver.find_elements(*self.NO_RESULTS)
            )
        )
        
    def search(self, value):
        self.open()
        self.type(self.SEARCH, value)
        self.click(self.APPLY)

    def apply_filters(self, status=None, priority=None, sort=None):
        self.open()
        if status is not None:
            self.select_by_visible_text(self.STATUS, status)
        if priority is not None:
            self.select_by_visible_text(self.PRIORITY, priority)
        if sort is not None:
            self.select_by_value(self.SORT, sort)
        self.click(self.APPLY)

    def reset_filters(self):
        self.click(self.RESET)

    def row_count(self):
        return len(self.driver.find_elements(*self.ROWS))

    def has_no_results(self):
        return self.exists(self.NO_RESULTS)

    def result_text(self):
        return self.text(self.RESULT_COUNT)

    def row_values(self):
        self.wait.until(
            lambda driver: driver.find_elements(*self.ROWS)
            or driver.find_elements(*self.NO_RESULTS)
        )

        rows = self.driver.find_elements(*self.ROWS)

        values = []
        for index in range(len(rows)):
            # Re-locate rows every time to avoid stale element references
            current_rows = self.driver.find_elements(*self.ROWS)

            if index >= len(current_rows):
                break

            cells = current_rows[index].find_elements(By.TAG_NAME, "td")
            values.append([cell.text.strip() for cell in cells])

        return values

    def open_first_ticket(self):
        self.wait.until(lambda driver: driver.find_elements(*self.VIEW_LINKS))[0].click()

    def logout(self):
        self.click(self.LOGOUT)
