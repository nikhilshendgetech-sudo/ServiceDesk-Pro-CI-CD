from selenium.webdriver.common.by import By
from .base_page import BasePage

class DashboardPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "h1")
    CREATE = (By.ID, "create-ticket")
    MY_TICKETS = (By.CSS_SELECTOR, "nav a[href='/tickets']")
    LOGOUT = (By.CSS_SELECTOR, "nav a[href='/logout']")
    RECENT_ROWS = (By.CSS_SELECTOR, "#recent-ticket-table tbody tr")
    STATS = (By.CSS_SELECTOR, ".stat")

    def title(self):
        return self.text(self.TITLE)

    def open_create_ticket(self):
        self.click(self.CREATE)

    def open_my_tickets(self):
        self.click(self.MY_TICKETS)

    def logout(self):
        self.click(self.LOGOUT)

    def recent_ticket_count(self):
        return len(self.driver.find_elements(*self.RECENT_ROWS))

    def stats_count(self):
        return len(self.driver.find_elements(*self.STATS))
