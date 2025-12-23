# Event Scheduler API

FastAPI-based Event Scheduler following the provided project specification. Implements clean architecture layers (API, services, repositories, transformers, schemas, domain) with stubbed PocketBase integration and sample data for quick start and testing.

## Getting Started

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Running Tests

```bash
pytest
```

## Project Layout

See `instruction.md` for the full specification. Key folders:
- `app/core` – configuration, logging, exceptions, dependencies
- `app/api/v1` – FastAPI routers for calendar, events, projects, notes, stats
- `app/services` – business logic layer with interfaces
- `app/repositories` – PocketBase data access (stubbed with sample data)
- `app/transformers` – response shaping helpers
- `app/schemas` – Pydantic models for API contracts
- `app/domain` – domain entities
- `app/background` – background task placeholders
- `app/tests` – unit and integration tests using sample data
