import os

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000").rstrip("/")
API_URL = os.getenv("API_URL", f"{BASE_URL}/api").rstrip("/")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

# Test-only demo credentials are configurable through environment variables.
APP_USERNAME = os.getenv("APP_USERNAME", "admin")
APP_PASSWORD = os.getenv("APP_PASSWORD", "admin123")
INVALID_PASSWORD = os.getenv("INVALID_PASSWORD", "invalid")

# Application values exposed by the current UI.
DEFAULT_CATEGORY = os.getenv("TEST_CATEGORY", "Software")
DEFAULT_PRIORITY = os.getenv("TEST_PRIORITY", "Medium")
DEFAULT_ASSIGNEE = os.getenv("TEST_ASSIGNEE", "QA Automation")
TEST_DESCRIPTION = os.getenv(
    "TEST_DESCRIPTION",
    "Automation test ticket created for ServiceDesk Pro regression.",
)

# Seed data created by the application on first run.
SEED_CATEGORY = os.getenv("SEED_CATEGORY", "Network")
SEED_PRIORITY = os.getenv("SEED_PRIORITY", "High")

# Business values exposed by the current ServiceDesk UI.
CATEGORY_NETWORK = "Network"
CATEGORY_ACCESS = "Access"
PRIORITY_HIGH = "High"
PRIORITY_LOW = "Low"
STATUS_RESOLVED = "Resolved"
STATUS_IN_PROGRESS = "In Progress"
SORT_TITLE_ASC = "title_asc"
INVALID_TICKET_ID = 999999999
API_TEST_ASSIGNEE = "API QA"
