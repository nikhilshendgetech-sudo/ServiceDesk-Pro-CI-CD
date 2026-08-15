# ServiceDesk Pro — Developer Application

A lightweight IT service desk application built as the System Under Test for an independent UI/API automation and CI/CD portfolio project.

## Features
- Demo authentication
- Ticket creation
- Ticket dashboard
- Search/filter
- Ticket detail and updates
- SQLite persistence
- REST API endpoints
- Health endpoint

## Run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app/app.py
```
Open `http://127.0.0.1:5000`.

Demo credentials: `admin / admin123`

## API
- GET `/api/health`
- POST `/api/auth/login`
- GET/POST `/api/tickets`
- GET/PUT/DELETE `/api/tickets/<id>`
