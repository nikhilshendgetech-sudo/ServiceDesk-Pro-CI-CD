from pathlib import Path

import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.api_client import APIClient
from utilities.config import APP_PASSWORD, APP_USERNAME, BASE_URL
from utilities.driver_factory import create_driver


@pytest.fixture
def driver(request):
    browser = create_driver()
    yield browser

    report = getattr(request.node, "rep_call", None)
    if report and report.failed:
        screenshot_dir = Path("screenshots")
        screenshot_dir.mkdir(exist_ok=True)
        browser.save_screenshot(screenshot_dir / f"{request.node.name}.png")
    browser.quit()


@pytest.fixture
def logged_in_driver(driver):
    driver.get(f"{BASE_URL}/login")
    LoginPage(driver).login(APP_USERNAME, APP_PASSWORD)
    return driver


@pytest.fixture
def api():
    client = APIClient()
    yield client
    client.session.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


# ============================================================
# PROFESSIONAL TEST NAMES
# ============================================================

def pytest_html_results_table_row(report, cells):

    test_name = report.nodeid.split("::")[-1]

    name_map = {

    # API Tests
    "test_health":
        "Verify API health status",

    "test_login_api":
        "Verify valid user login API",

    "test_invalid_login_api":
        "Verify invalid login API is rejected",

    "test_get_tickets_api":
        "Verify tickets can be retrieved",

    "test_create_and_get_ticket_api":
        "Verify ticket can be created and retrieved",

    "test_update_ticket_api":
        "Verify ticket can be updated",

    "test_delete_ticket_api":
        "Verify ticket can be deleted",

    "test_invalid_ticket_returns_404":
        "Verify invalid ticket returns 404",

    "test_create_ticket_validation":
        "Verify ticket creation validation",


    # UI - Login
    "test_valid_login":
        "Verify valid user login",

    "test_invalid_login":
        "Verify invalid login is rejected",


    # UI - Ticket Workflow
    "test_create_ticket":
        "Verify user can create a ticket",

    "test_create_ticket_cancel_returns_to_my_tickets":
        "Verify cancel returns to My Tickets",

    "test_search_by_title":
        "Verify tickets can be searched by title",

    "test_search_by_ticket_category":
        "Verify tickets can be searched by category",

    "test_search_no_results":
        "Verify no-result search displays empty state",

    "test_filter_by_priority":
        "Verify tickets can be filtered by priority",

    "test_filter_by_status":
        "Verify tickets can be filtered by status",

    "test_sort_by_title_ascending":
        "Verify tickets can be sorted by title",

    "test_update_ticket":
        "Verify user can update a ticket",

    "test_delete_ticket":
        "Verify user can delete a ticket",

    "test_logout":
        "Verify user can logout",
    }

    test_name = name_map.get(test_name, test_name)

    cells[1] = f"<td class='col-testId'>{test_name}</td>"


# ============================================================
# REPORT TITLE
# ============================================================

def pytest_html_report_title(report):

    report.title = "ServiceDesk Pro Automation Test Report"


# ============================================================
# PROFESSIONAL REPORT DESIGN
# ============================================================

# ============================================================
# PROFESSIONAL REPORT DESIGN
# ============================================================

def pytest_html_results_summary(prefix, summary, postfix, session):

    css = """
    <style>

    /* ============================================================
       GLOBAL PAGE
    ============================================================ */

    body {
        font-family: "Segoe UI", Arial, Helvetica, sans-serif;
        background: #f5f7fa;
        color: #1f2937;
        margin: 0;
        padding: 24px 30px;
    }


    /* ============================================================
       REPORT TITLE
    ============================================================ */

    h1 {
        background: linear-gradient(
            135deg,
            #172554,
            #1e3a8a
        );

        color: #ffffff;

        padding: 22px 26px;

        margin: 0 0 10px 0;

        border-radius: 8px;

        font-size: 26px;

        font-weight: 600;

        letter-spacing: 0.2px;

        box-shadow:
            0 3px 10px rgba(15, 23, 42, 0.12);
    }


    h2 {
        color: #172554;

        font-size: 18px;

        font-weight: 600;

        margin: 0;
    }

    /* ========================================================
       REPORT GENERATED LINE
       Remove "by pytest-html v4.2.0"
    ======================================================== */

    body > p:first-of-type {
        color: #6b7280;
        font-size: 12px;
        margin: 0 0 22px 2px;
    }

    /* ============================================================
       COMMON SECTION CARD
       Environment / Summary / Results
    ============================================================ */

    #environment-header,
    .summary__data {

        background: #ffffff;

        border: 1px solid #d9e0e7;

        box-shadow:
            0 2px 8px rgba(15, 23, 42, 0.05);
    }


    /* ============================================================
       ENVIRONMENT HEADER
    ============================================================ */

    #environment-header {

        border-radius: 8px 8px 0 0;

        padding: 0 18px;
    }


    #environment-header h2 {

        padding: 14px 0;

        font-size: 17px;

        color: #172554;
    }


    /* ============================================================
       ENVIRONMENT TABLE
    ============================================================ */

    #environment {

        width: 100%;

        background: #ffffff;

        border: 1px solid #d9e0e7;

        border-top: none;

        border-radius: 0 0 8px 8px;

        margin-bottom: 24px;

        box-shadow:
            0 2px 8px rgba(15, 23, 42, 0.05);
    }


    #environment td {

        padding: 10px 14px;

        border: 1px solid #e5e7eb;

        vertical-align: middle;

        font-size: 13px;
    }


    #environment td:first-child {

        width: 180px;

        background: #f8fafc;

        color: #374151;

        font-weight: 600;
    }


    #environment td:last-child {

        color: #4b5563;

        background: #ffffff;
    }


    #environment ul {

        margin: 0;

        padding-left: 20px;
    }


    /* ============================================================
       SUMMARY CONTAINER
    ============================================================ */

    .summary {

        width: 100%;

        margin: 0 0 24px 0;
    }


    .summary__data {

        box-sizing: border-box;

        border-radius: 8px;

        padding: 18px 20px;

        margin: 0;
    }


    /* ============================================================
       SUMMARY HEADING
    ============================================================ */

    .summary__data h2 {

        padding-bottom: 11px;

        margin-bottom: 12px;

        border-bottom: 1px solid #e5e7eb;

        font-size: 18px;

        color: #172554;
    }


    /* ============================================================
       TEST COUNT
    ============================================================ */

    .run-count {

        display: block;

        margin: 0 0 8px 0;

        padding: 9px 12px;

        background: #f8fafc;

        border-left: 3px solid #1e3a8a;

        border-radius: 4px;

        color: #374151;

        font-size: 13px;

        font-weight: 500;
    }


    /* ============================================================
       FILTER DESCRIPTION
    ============================================================ */

    .filter {

        margin: 6px 0 14px 0;

        color: #6b7280;

        font-size: 12px;
    }


    /* ============================================================
       FILTER + COLLAPSE CONTROLS
    ============================================================ */

    .controls {

        display: flex;

        align-items: center;

        justify-content: space-between;

        gap: 20px;

        width: 100%;

        box-sizing: border-box;

        padding: 11px 12px;

        background: #f8fafc;

        border: 1px solid #e5e7eb;

        border-radius: 6px;
    }


    /* ============================================================
       FILTER CHECKBOXES
    ============================================================ */

    .filters {

        display: flex;

        align-items: center;

        flex-wrap: nowrap;

        gap: 4px;

        white-space: nowrap;

        color: #4b5563;

        line-height: 1.4;
    }


    .filters input {

        width: 13px;

        height: 13px;

        margin: 0 3px 0 5px;

        vertical-align: middle;

        accent-color: #1e3a8a;
    }


    .filters span {

        display: inline-block;

        margin-right: 4px;

        font-size: 12px;

        font-weight: 500;

        white-space: nowrap;
    }


    /* ============================================================
       STATUS COLORS
    ============================================================ */

    .filters .passed,
    .passed,
    .passed .col-result {

        color: #15803d !important;

        font-weight: 600;
    }


    .filters .failed,
    .failed,
    .failed .col-result {

        color: #dc2626 !important;

        font-weight: 600;
    }


    .filters .skipped,
    .skipped,
    .skipped .col-result {

        color: #b45309 !important;

        font-weight: 600;
    }


    .filters .error,
    .error,
    .error .col-result {

        color: #dc2626 !important;

        font-weight: 600;
    }


    .filters .xfailed,
    .xfailed {

        color: #b45309 !important;
    }


    .filters .xpassed,
    .xpassed {

        color: #7c3aed !important;
    }


    .filters .rerun,
    .rerun {

        color: #2563eb !important;
    }


    /* ============================================================
       SHOW / HIDE DETAILS
    ============================================================ */

    .collapse {

        display: flex;

        align-items: center;

        justify-content: flex-end;

        white-space: nowrap;

        flex-shrink: 0;
    }


    .collapse button {

        color: #1e3a8a;

        background: transparent;

        border: none;

        padding: 3px 5px;

        font-size: 12px;

        font-weight: 500;

        cursor: pointer;
    }


    .collapse button:hover {

        color: #172554;

        text-decoration: underline;
    }


    /* ============================================================
       RESULTS TABLE
    ============================================================ */

    #results-table {

        width: 100%;

        margin-top: 20px;

        background: #ffffff;

        border: 1px solid #d9e0e7;

        border-radius: 8px;

        overflow: hidden;

        box-shadow:
            0 2px 8px rgba(15, 23, 42, 0.05);
    }


    #results-table th {

        background: #172554;

        color: #ffffff;

        padding: 12px 14px;

        border: none;

        font-size: 13px;

        font-weight: 600;

        text-align: left;
    }


    #results-table td {

        padding: 11px 14px;

        border: 1px solid #e5e7eb;

        color: #374151;

        font-size: 13px;

        vertical-align: middle;
    }


    #results-table tbody tr:nth-child(even) {

        background: #fafbfc;
    }


    #results-table tbody tr:hover {

        background: #f1f5f9;
    }


    /* ============================================================
       RESULT COLUMN
    ============================================================ */

    #results-table .col-result {

        width: 100px;

        font-weight: 600;
    }


    /* ============================================================
       TEST COLUMN
    ============================================================ */

    #results-table .col-testId {

        color: #1f2937;

        font-weight: 500;
    }


    /* ============================================================
       DURATION COLUMN
    ============================================================ */

    #results-table .col-duration {

        width: 100px;

        color: #4b5563;

        font-family:
            "Consolas",
            "Courier New",
            monospace;

        text-align: center;
    }


    /* ============================================================
       LINKS COLUMN
    ============================================================ */

    #results-table .col-links {

        width: 70px;

        text-align: center;
    }


    /* ============================================================
       LINKS
    ============================================================ */

    a {

        color: #1e3a8a;

        text-decoration: none;
    }


    a:hover {

        color: #172554;

        text-decoration: underline;
    }


    /* ============================================================
       SORTING
    ============================================================ */

    .sortable {

        cursor: pointer;
    }


    .sortable:hover {

        background: #1e3a8a;
    }


    /* ============================================================
       DETAILS / LOG
    ============================================================ */

    .extras-row {

        background: #f8fafc;
    }


    .logwrapper {

        border: 1px solid #d9e0e7;

        border-radius: 6px;

        background: #ffffff;
    }


    .log {

        background: #f8fafc;

        color: #374151;

        font-family:
            "Consolas",
            "Courier New",
            monospace;

        font-size: 12px;

        line-height: 1.5;
    }


    /* ============================================================
       RESPONSIVE
    ============================================================ */

    @media (max-width: 1000px) {

        body {

            padding: 15px;
        }


        .controls {

            flex-wrap: wrap;

            align-items: flex-start;
        }


        .filters {

            flex-wrap: wrap;

            white-space: normal;
        }


        .collapse {

            justify-content: flex-start;
        }

    }

    </style>
     
    <script>
    /* ========================================================
       REMOVE pytest-html VERSION TEXT
    ======================================================== */

    document.addEventListener("DOMContentLoaded", function () {

        const reportInfo = document.querySelector(
            "body > p:first-of-type"
        );

        if (reportInfo) {

            const text = reportInfo.textContent;

            const generatedPart = text.split(" by ")[0];

            reportInfo.textContent = generatedPart;
        }

    });

    </script>
    """

    prefix.extend([css])
