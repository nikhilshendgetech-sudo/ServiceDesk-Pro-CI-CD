from selenium.webdriver.common.by import By
from .base_page import BasePage

class CreateTicketPage(BasePage):
    TITLE = (By.ID, "ticket-title")
    DESCRIPTION = (By.ID, "ticket-description")
    CATEGORY = (By.ID, "ticket-category")
    PRIORITY = (By.ID, "ticket-priority")
    SUBMIT = (By.ID, "submit-ticket")
    CANCEL = (By.ID, "cancel-ticket")
    ERROR = (By.ID, "form-error")

    def create(self, title, description, category="Software", priority="Medium"):
        self.type(self.TITLE, title)
        self.type(self.DESCRIPTION, description)
        self.select_by_visible_text(self.CATEGORY, category)
        self.select_by_visible_text(self.PRIORITY, priority)
        self.click(self.SUBMIT)

    def cancel(self):
        self.click(self.CANCEL)

    def error_message(self):
        return self.text(self.ERROR)
