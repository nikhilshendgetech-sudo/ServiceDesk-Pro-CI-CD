from pages.create_ticket_page import CreateTicketPage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.my_tickets_page import MyTicketsPage
from pages.ticket_page import TicketPage
from utilities.config import (
    CATEGORY_NETWORK,
    DEFAULT_ASSIGNEE,
    DEFAULT_CATEGORY,
    DEFAULT_PRIORITY,
    PRIORITY_HIGH,
    SORT_TITLE_ASC,
    STATUS_IN_PROGRESS,
    STATUS_RESOLVED,
)
from utilities.test_data import ticket_data, unique_title


def create_ticket(driver, prefix, category=DEFAULT_CATEGORY, priority=DEFAULT_PRIORITY):
    dashboard = DashboardPage(driver)
    dashboard.open_create_ticket()
    data = ticket_data(prefix, category, priority)
    CreateTicketPage(driver).create(**data)
    return TicketPage(driver), data


def test_create_ticket(logged_in_driver):
    ticket, data = create_ticket(logged_in_driver, "UI Create Ticket")
    assert ticket.title() == data["title"]
    assert ticket.ticket_id() is not None


def test_create_ticket_cancel_returns_to_my_tickets(logged_in_driver):
    DashboardPage(logged_in_driver).open_create_ticket()
    CreateTicketPage(logged_in_driver).cancel()
    assert "/tickets" in logged_in_driver.current_url


def test_search_by_title(logged_in_driver):
    _, data = create_ticket(logged_in_driver, "UI Search Title Ticket")
    tickets = MyTicketsPage(logged_in_driver)
    tickets.search(data["title"])
    rows = tickets.row_values()
    assert len(rows) == 1
    assert rows[0][1].splitlines()[0] == data["title"]


def test_search_by_ticket_category(logged_in_driver):
    _, data = create_ticket(logged_in_driver, "UI Search Category Ticket", category=CATEGORY_NETWORK)
    tickets = MyTicketsPage(logged_in_driver)
    tickets.search(data["category"])
    rows = tickets.row_values()
    assert any(row[1].splitlines()[0] == data["title"] and row[2] == data["category"] for row in rows)


def test_search_no_results(logged_in_driver):
    tickets = MyTicketsPage(logged_in_driver)
    tickets.search(unique_title("No Result Ticket"))
    assert tickets.has_no_results()
    assert tickets.row_count() == 0


def test_filter_by_priority(logged_in_driver):
    _, data = create_ticket(logged_in_driver, "UI Priority Filter Ticket", priority=PRIORITY_HIGH)
    tickets = MyTicketsPage(logged_in_driver)
    tickets.apply_filters(priority=data["priority"])
    assert tickets.row_count() >= 1
    assert all(row[3] == data["priority"] for row in tickets.row_values())


def test_filter_by_status(logged_in_driver):
    ticket, _ = create_ticket(logged_in_driver, "UI Status Filter Ticket")
    ticket.update(STATUS_RESOLVED, DEFAULT_PRIORITY, DEFAULT_ASSIGNEE)
    tickets = MyTicketsPage(logged_in_driver)
    tickets.apply_filters(status=STATUS_RESOLVED)
    assert tickets.row_count() >= 1
    assert all(row[4] == STATUS_RESOLVED for row in tickets.row_values())


def test_sort_by_title_ascending(logged_in_driver):
    create_ticket(logged_in_driver, "AAA UI Sort Ticket")
    tickets = MyTicketsPage(logged_in_driver)
    tickets.open()
    create_ticket(logged_in_driver, "ZZZ UI Sort Ticket")
    tickets.apply_filters(sort=SORT_TITLE_ASC)
    titles = [row[1].splitlines()[0] for row in tickets.row_values()]
    assert titles == sorted(titles, key=str.lower)


def test_update_ticket(logged_in_driver):
    ticket, _ = create_ticket(logged_in_driver, "UI Update Ticket")
    ticket.update(STATUS_IN_PROGRESS, PRIORITY_HIGH, DEFAULT_ASSIGNEE)
    assert ticket.status_value() == STATUS_IN_PROGRESS
    assert ticket.priority_value() == PRIORITY_HIGH
    assert ticket.assignee_value() == DEFAULT_ASSIGNEE


def test_delete_ticket(logged_in_driver):
    ticket, data = create_ticket(logged_in_driver, "UI Delete Ticket")
    ticket.delete()
    tickets = MyTicketsPage(logged_in_driver)
    tickets.search(data["title"])
    assert tickets.has_no_results()
    assert tickets.row_count() == 0


def test_logout(logged_in_driver):
    DashboardPage(logged_in_driver).logout()
    assert "/login" in logged_in_driver.current_url
    assert LoginPage(logged_in_driver).exists(LoginPage.USERNAME)
