from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.config import APP_PASSWORD, APP_USERNAME, BASE_URL, INVALID_PASSWORD


def test_valid_login(driver):
    driver.get(f"{BASE_URL}/login")
    LoginPage(driver).login(APP_USERNAME, APP_PASSWORD)
    assert DashboardPage(driver).title() == "IT Support Dashboard"


def test_invalid_login(driver):
    driver.get(f"{BASE_URL}/login")
    LoginPage(driver).login(APP_USERNAME, INVALID_PASSWORD)
    assert LoginPage(driver).error_message() == "Invalid username or password"
