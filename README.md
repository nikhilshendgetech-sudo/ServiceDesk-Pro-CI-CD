# ServiceDesk Pro — Complete Portfolio Project

A two-repository demonstration of a developer-owned IT service desk application and an independent UI/API automation framework integrated with CI/CD.

## Repositories

1. `servicedesk-app` — Flask + SQLite application under test
2. `servicedesk-automation` — Selenium + Requests + Pytest automation with GitHub Actions

## End-to-end flow

Developer changes application → application repository → CI environment → API/UI regression → HTML report → PASS/FAIL → automation/application fix → automatic re-run.

The automation suite is kept aligned with the application's current UI and API. Test data, credentials and reusable API/browser behavior are centralized to keep the test code clean and maintainable.
