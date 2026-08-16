from selenium.webdriver.common.by import By

from .base_page import BasePage


class TicketPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "h1")
    TICKET_ID = (By.CSS_SELECTOR, ".eyebrow")
    STATUS = (By.NAME, "status")
    PRIORITY = (By.NAME, "priority")
    ASSIGNEE = (By.NAME, "assignee")
    UPDATE = (By.ID, "update-ticket")
    DELETE = (By.ID, "delete-ticket")

    def title(self):
        return self.text(self.TITLE)

    def ticket_id(self):
        import re

        match = re.search(r"TICKET #(\d+)", self.text(self.TICKET_ID))
        return int(match.group(1)) if match else None

    def update(self, status, priority, assignee):
        self.select_by_visible_text(self.STATUS, status)
        self.select_by_visible_text(self.PRIORITY, priority)
        self.type(self.ASSIGNEE, assignee)
        self.click(self.UPDATE)

        self.wait.until(
            lambda driver: driver.find_element(*self.STATUS).is_displayed()
        )

    def delete(self):
        self.click(self.DELETE)
        self.accept_alert()
        self.wait_for_path("/tickets")

    def status_value(self):
        return self.selected_value(self.STATUS)

    def priority_value(self):
        return self.selected_value(self.PRIORITY)

    def assignee_value(self):
        return self.driver.find_element(*self.ASSIGNEE).get_attribute("value")
