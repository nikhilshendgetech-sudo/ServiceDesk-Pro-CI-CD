# ServiceDesk Pro — Complete Portfolio Project

[![ServiceDesk Regression CI](https://github.com/nikhilshendgetech-sudo/ServiceDesk-Pro-CI-CD/actions/workflows/ci.yml/badge.svg)](https://github.com/nikhilshendgetech-sudo/ServiceDesk-Pro-CI-CD/actions/workflows/ci.yml)

A complete IT Service Desk portfolio project demonstrating a developer-owned Flask application and an independent UI/API automation framework integrated with CI/CD.

The project is organized into two parts:

- `servicedesk-app` — Flask + SQLite ServiceDesk application under test
- `servicedesk-automation` — Selenium + Requests + Pytest automation framework with GitHub Actions CI/CD

---

## Project Overview

ServiceDesk Pro demonstrates an end-to-end QA automation workflow where application changes can automatically trigger a regression suite through GitHub Actions.

### End-to-end flow

```text
Developer changes application
        ↓
Git push / Pull Request
        ↓
GitHub Actions CI
        ↓
Checkout repository
        ↓
Install application & automation dependencies
        ↓
Start ServiceDesk application
        ↓
Health check
        ↓
Run API + UI regression tests
        ↓
Generate HTML test report
        ↓
Upload report / failure screenshots / application logs
        ↓
PASS / FAIL
```

The automation suite is kept aligned with the application's current UI and API. Test data, credentials, reusable page behavior, API behavior, and configuration are centralized to keep the framework maintainable.

---

## Repository Structure

```text
ServiceDesk-Pro-CI-CD/
│
├── servicedesk-app/
│   ├── app/
│   │   └── app.py
│   ├── requirements.txt
│   └── ...
│
├── servicedesk-automation/
│   ├── pages/
│   │   ├── base_page.py
│   │   ├── login_page.py
│   │   ├── my_tickets_page.py
│   │   └── ticket_page.py
│   │
│   ├── tests/
│   │   ├── api/
│   │   │   └── test_tickets.py
│   │   └── ui/
│   │       ├── test_login.py
│   │       └── test_ticket_workflow.py
│   │
│   ├── utilities/
│   │   └── config.py
│   │
│   ├── requirements.txt
│   ├── pytest.ini
│   └── ...
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .gitignore
└── README.md
```

---

## Technology Stack

### Application

- Python
- Flask
- SQLite
- HTML/CSS

### Automation

- Python 3.13
- Selenium
- Requests
- Pytest
- pytest-html
- Page Object Model (POM)

### CI/CD

- GitHub Actions
- Ubuntu runner
- Automated application startup
- Application health check
- Automated regression execution
- HTML test report
- Failure screenshots
- Application logs

---

## Automation Framework

The automation framework covers both REST API and browser-based UI testing.

### API Automation

API tests validate:

- Application health
- Login API
- Invalid login
- Get tickets
- Create ticket
- Get created ticket
- Update ticket
- Delete ticket
- Invalid ticket handling
- Ticket creation validation

API automation is implemented using Python `Requests` and `Pytest`.

### UI Automation

UI tests cover:

- Valid login
- Invalid login
- Ticket creation
- Cancel ticket creation
- Search by title
- Search by ticket category
- Search with no results
- Filter by priority
- Filter by status
- Sort by title
- Update ticket
- Delete ticket
- Logout

---

## Test Coverage

The current regression suite contains:

**22 automated tests**

The suite covers both API and UI workflows.

Example successful execution:

```text
======================== 22 passed ========================
```

The same regression suite is executed locally and through GitHub Actions CI.

---

## Page Object Model

The UI automation follows the Page Object Model design pattern.

Reusable page classes include:

- `BasePage`
- `LoginPage`
- `MyTicketsPage`
- `TicketPage`

Common browser operations such as:

- click
- type
- select dropdown values
- read text
- wait for URL/path
- alert handling

are centralized in `BasePage`.

This keeps test cases readable and reduces duplicated Selenium code.

---

## Test Data and Configuration

Reusable test data and configuration are centralized so that test cases do not contain unnecessary hard-coded values.

This includes items such as:

- Base URL
- Test credentials
- Ticket categories
- Ticket statuses
- Priorities
- Assignees
- Test-specific values

---

## Pytest Configuration

The automation framework uses `pytest.ini` for test discovery and HTML report generation.

Example:

```ini
[pytest]
testpaths = tests
addopts = -v --html=reports/test_report.html --self-contained-html
python_files = test_*.py
```

---

## Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/nikhilshendgetech-sudo/ServiceDesk-Pro-CI-CD.git
cd ServiceDesk-Pro-CI-CD
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install application dependencies

```bash
pip install -r servicedesk-app/requirements.txt
```

### 4. Install automation dependencies

```bash
pip install -r servicedesk-automation/requirements.txt
```

### 5. Start the application

```bash
python servicedesk-app/app/app.py
```

The application runs locally on:

```text
http://127.0.0.1:5000
```

### 6. Run the automation suite

Open another terminal and run:

```bash
cd servicedesk-automation
pytest
```

The HTML report is generated at:

```text
servicedesk-automation/reports/test_report.html
```

---

## CI/CD Pipeline

The GitHub Actions workflow is located at:

```text
.github/workflows/ci.yml
```

The workflow runs automatically when changes are pushed to the configured branch or when a Pull Request is created.

It can also be started manually using GitHub Actions `workflow_dispatch`.

### CI pipeline steps

1. Checkout repository
2. Set up Python 3.13
3. Install application dependencies
4. Install automation dependencies
5. Start the ServiceDesk application
6. Wait for the application health endpoint
7. Execute the complete Pytest regression suite
8. Generate the HTML report
9. Upload the HTML report as an artifact
10. Upload failure screenshots when available
11. Upload application logs when available

---

## CI Test Result

The pipeline has been successfully validated with:

```text
22 passed
```

This confirms that the API and UI regression suite can execute successfully in the GitHub Actions environment.

---

## Test Reporting

The framework generates a self-contained HTML report using `pytest-html`.

The report provides:

- Test case names
- Pass/fail status
- Execution information
- Environment information
- Test duration
- Failure details

GitHub Actions uploads the generated report as a workflow artifact so it can be reviewed after the CI run.

---

## Failure Evidence

When UI tests fail, screenshots can be stored in:

```text
servicedesk-automation/screenshots/
```

GitHub Actions uploads available screenshots as workflow artifacts.

Application logs are also uploaded when available:

```text
app.log
```

This helps with debugging failures directly from the CI run.

---

## GitHub Actions Workflow

The project uses the following workflow:

```text
.github/workflows/ci.yml
```

Workflow name:

```text
ServiceDesk Regression CI
```

The workflow is designed to provide automated regression feedback whenever application or automation changes are pushed.

---

## .gitignore

Generated and environment-specific files are excluded from source control, including:

- Python cache files
- Virtual environments
- Pytest cache
- Logs
- HTML reports
- Screenshots
- IDE files
- Build artifacts
- Node modules
- Environment files

---

## Project Highlights

- End-to-end ServiceDesk application testing
- UI automation using Selenium
- REST API automation using Requests
- Pytest-based test execution
- Page Object Model architecture
- Reusable automation utilities
- Centralized test configuration
- 22 automated regression tests
- GitHub Actions CI/CD integration
- Automated application startup in CI
- Application health validation
- HTML test reporting
- Failure screenshot collection
- Application log collection
- Local and CI execution support

---

## Portfolio Value

This project demonstrates practical experience in:

```text
Python
   ↓
Selenium UI Automation
   +
REST API Automation
   ↓
Pytest Regression Framework
   ↓
GitHub Actions CI/CD
   ↓
Automated Test Reporting
```

It represents a complete automation workflow rather than only a collection of individual test scripts.

---
