# ServiceDesk Pro — Test Automation & CI/CD

Independent Selenium UI and REST API automation for the ServiceDesk Pro application.

## Automation approach

- Selenium + Pytest using Page Object Model
- Requests-based REST API automation
- Reusable base page, API client and test-data helpers
- Unique test data to avoid failures caused by previous test runs
- Centralized environment/configuration values
- Failure screenshots
- Self-contained HTML reporting
- GitHub Actions CI pipeline

## Current application coverage

The suite is aligned with the current ServiceDesk Pro UI and API.

### UI regression

- Valid login
- Invalid login
- Create ticket
- Cancel ticket creation
- Search by ticket title
- Search using ticket category through the global Search field
- Search with no results
- Filter by priority
- Filter by status
- Sort tickets by title A–Z
- Update ticket
- Delete ticket with confirmation alert
- Logout

The current UI does **not** have a separate Category filter, so category coverage is validated through the global Search field instead.

### API regression

- Health check
- Valid login
- Invalid login
- Get tickets
- Create and get ticket
- Update ticket
- Delete ticket
- Invalid ticket
- Create-ticket validation

## Project structure

```text
servicedesk-automation/
├── pages/                 # Page Object Model
├── tests/
│   ├── ui/                # Selenium UI tests
│   └── api/               # REST API tests
├── utilities/
│   ├── api_client.py      # Reusable API client
│   ├── config.py          # Environment and test configuration
│   └── test_data.py       # Unique and reusable test data
├── conftest.py            # Shared pytest fixtures
└── pytest.ini
```

## Run locally

Start the ServiceDesk Pro application first on port 5000.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

Optional environment variables:

```text
BASE_URL=http://127.0.0.1:5000
API_URL=http://127.0.0.1:5000/api
HEADLESS=true
APP_USERNAME=admin
APP_PASSWORD=admin123
```

The demo credentials have defaults for the local portfolio application, but can be overridden without changing the test code.

## Reporting

Pytest generates a self-contained HTML report at:

```text
reports/test_report.html
```

Screenshots are captured automatically for failed tests under:

```text
screenshots/
```

## CI pipeline

The GitHub Actions workflow checks out the application and automation repositories, starts the Flask application, waits for `/api/health`, and runs the complete API/UI regression suite.
