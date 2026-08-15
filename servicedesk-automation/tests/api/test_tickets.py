from utilities.config import (
    API_TEST_ASSIGNEE,
    APP_PASSWORD,
    APP_USERNAME,
    CATEGORY_ACCESS,
    DEFAULT_CATEGORY,
    DEFAULT_PRIORITY,
    INVALID_PASSWORD,
    INVALID_TICKET_ID,
    PRIORITY_HIGH,
    PRIORITY_LOW,
    STATUS_RESOLVED,
)
from utilities.test_data import ticket_data


def create_ticket(api, prefix, category=DEFAULT_CATEGORY, priority=DEFAULT_PRIORITY):
    data = ticket_data(prefix, category, priority)
    response = api.post("/tickets", json=data)
    assert response.status_code == 201
    return response.json(), data


def test_health(api):
    response = api.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "UP"


def test_login_api(api):
    response = api.post(
        "/auth/login",
        json={"username": APP_USERNAME, "password": APP_PASSWORD},
    )
    assert response.status_code == 200
    assert response.json()["token"]


def test_invalid_login_api(api):
    response = api.post(
        "/auth/login",
        json={"username": APP_USERNAME, "password": INVALID_PASSWORD},
    )
    assert response.status_code == 401


def test_get_tickets_api(api):
    response = api.get("/tickets")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_and_get_ticket_api(api):
    created, data = create_ticket(api, "API Create Get Ticket")
    ticket_id = created["id"]

    fetched = api.get(f"/tickets/{ticket_id}")
    assert fetched.status_code == 200
    assert fetched.json()["title"] == data["title"]


def test_update_ticket_api(api):
    created, _ = create_ticket(api, "API Update Ticket")
    ticket_id = created["id"]

    updated = api.put(
        f"/tickets/{ticket_id}",
        json={
            "status": STATUS_RESOLVED,
            "priority": PRIORITY_HIGH,
            "assignee": API_TEST_ASSIGNEE,
        },
    )
    assert updated.status_code == 200
    body = updated.json()
    assert body["status"] == STATUS_RESOLVED
    assert body["priority"] == PRIORITY_HIGH
    assert body["assignee"] == API_TEST_ASSIGNEE


def test_delete_ticket_api(api):
    created, _ = create_ticket(api, "API Delete Ticket", CATEGORY_ACCESS, PRIORITY_LOW)
    ticket_id = created["id"]

    deleted = api.delete(f"/tickets/{ticket_id}")
    assert deleted.status_code == 204

    fetched = api.get(f"/tickets/{ticket_id}")
    assert fetched.status_code == 404


def test_invalid_ticket_returns_404(api):
    response = api.get(f"/tickets/{INVALID_TICKET_ID}")
    assert response.status_code == 404


def test_create_ticket_validation(api):
    response = api.post("/tickets", json={"title": "Missing fields"})
    assert response.status_code == 400
