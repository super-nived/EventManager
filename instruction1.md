Complete Folder Structure Explanation
Let me explain every folder and file's purpose in your Event Scheduler project.

app/
├── main.py
├── __init__.py
│
├── core/
├── api/
├── domain/
├── repositories/
├── integrations/
├── schemas/
├── background/
├── cache/
├── tests/
└── scripts/

1. main.py - Application Entry Point
Purpose: Starts your FastAPI application
What it does:

Creates FastAPI app instance
Registers all routers (API endpoints)
Adds middleware (CORS, authentication)
Starts background tasks
Connects to database on startup
Disconnects on shutdown

User Request → main.py → Routes to correct API endpoint

2. core/ - Framework Utilities (Shared by Everyone)
Purpose: Cross-cutting concerns used throughout the entire application
core/
├── __init__.py
├── config.py              # Environment variables & settings
├── security.py            # JWT token verification, password hashing
├── responses.py           # Standard API response format
├── exceptions.py          # Custom error classes
├── error_handler.py       # Global error handling
├── logging_config.py      # Logging setup
└── dependencies.py        # FastAPI dependency injection
FileUse Caseconfig.pyLoad PocketBase URL, API keys, JWT secrets from .env filesecurity.pyVerify user tokens, check permissionsresponses.pyEnsure all APIs return same format: {success, data, message}exceptions.pyDefine errors: NotFoundError, ValidationError, UnauthorizedErrorerror_handler.pyCatch all errors and return proper HTTP responseslogging_config.pyConfigure log format, log levels, where to save logsdependencies.pyCreate database connections, get current user for routes
Example Usage:
python# In any file
from app.core.config import get_settings
from app.core.exceptions import NotFoundError
from app.core.responses import success_response

settings = get_settings()
print(settings.pocketbase_url)  # "http://localhost:8090"
```

---

## 3. `api/` - HTTP Endpoints (Routes)

**Purpose:** Receive HTTP requests, call services, return responses
```
api/
├── __init__.py
└── v1/                          # Version 1 of your API
    ├── __init__.py
    ├── router.py                # Combines all routes
    ├── calendar.py              # GET /calendar/year/2025
    ├── events.py                # GET /events, GET /events/{id}
    ├── stats.py                 # GET /stats/summary
    ├── notes.py                 # GET/POST /projects/{id}/notes
    └── dependencies.py          # Route-specific helpers
FileEndpointsUse Casecalendar.py/calendar/year/{year}, /calendar/month/{year}/{month}Year view, Month view, Week view for UIevents.py/events, /events/{id}, /events/{id}/detailList events, Get event detail (modal)stats.py/stats/summary, /stats/monthlyDashboard cards (Total, On Track, Delayed)notes.py/projects/{id}/notesAdd/view notes for project events
Key Rule: API layer is THIN - no business logic here!
python# api/v1/events.py
@router.get("/events/{event_id}")
async def get_event_detail(
    event_id: str,
    event_manager: EventManager = Depends(get_event_manager)
):
    # Just call service and return - no logic here
    return await event_manager.get_detail(event_id)
```

---

## 4. `domain/` - Business Logic (THE HEART)

**Purpose:** All business rules, calculations, and event handling
```
domain/
├── __init__.py
│
└── events/                      # ⭐ MAIN EVENT SYSTEM
    ├── __init__.py
    ├── manager.py               # EventManager - main orchestrator
    ├── registry.py              # Plugin registration
    ├── factory.py               # Creates handlers
    │
    ├── base/                    # 📋 INTERFACES (Contracts)
    │   ├── __init__.py
    │   ├── event_handler.py     # IEventHandler interface
    │   ├── event_calculator.py  # IEventCalculator interface
    │   ├── event_status_resolver.py
    │   ├── event_transformer.py
    │   └── event_schemas.py
    │
    └── types/                   # 📦 EVENT TYPE IMPLEMENTATIONS
        │
        ├── project/             # ─── PROJECT MODULE ───
        │   ├── __init__.py
        │   ├── handler.py       # Main handler
        │   ├── calculator.py    # BOM %, WO % calculations
        │   ├── status_resolver.py # Delayed if BOM missing
        │   ├── transformer.py   # Shape data for API
        │   ├── schemas.py       # ProjectDetail, BOMItem, WorkOrder
        │   └── config.py        # Color: purple, icon, label
        │
        ├── maintenance/         # ─── MAINTENANCE MODULE ───
        │   ├── __init__.py
        │   ├── handler.py       # Main handler
        │   ├── calculator.py    # Equipment uptime, parts check
        │   ├── status_resolver.py # Delayed if overdue
        │   ├── transformer.py
        │   ├── schemas.py       # MaintenanceDetail, Equipment
        │   └── config.py        # Color: amber, icon, label
        │
        ├── training/            # ─── TRAINING MODULE ───
        │   ├── __init__.py
        │   ├── handler.py       # Main handler
        │   ├── calculator.py    # Attendance %, completion rate
        │   ├── status_resolver.py # Delayed if low attendance
        │   ├── transformer.py
        │   ├── schemas.py       # TrainingDetail, Participant
        │   └── config.py        # Color: blue, icon, label
        │
        └── _template/           # 🔮 TEMPLATE FOR NEW TYPES
            └── ...
Detailed Breakdown:
manager.py - EventManager
Purpose: Single entry point for all event operations
pythonclass EventManager:
    """
    Use Cases:
    - get_detail(event_id) → Returns Project/Maintenance/Training detail
    - get_calendar_data(year, month) → Returns events for calendar
    - get_stats() → Returns dashboard statistics
    """
registry.py - EventRegistry
Purpose: Knows all available event types
python# Registered event types:
# - "project" → ProjectHandler
# - "maintenance" → MaintenanceHandler  
# - "training" → TrainingHandler
```

#### `base/` - Interfaces
**Purpose:** Contracts that ALL event types must follow
```
Every event type MUST implement:
├── get_detail()           → Return full event information
├── calculate_status()     → Return on-track/delayed
├── get_summary_stats()    → Return aggregated numbers
└── transform()            → Convert DB data to API response
```

#### `types/project/` - Project Event Module

| File | Purpose |
|------|---------|
| `handler.py` | Main class - coordinates all project operations |
| `calculator.py` | Calculate: BOM completion %, Work Order %, delay days |
| `status_resolver.py` | Rules: If critical BOM missing → "delayed" |
| `transformer.py` | Convert raw DB data to `ProjectDetailResponse` |
| `schemas.py` | Pydantic models: `BOMItem`, `WorkOrder`, `ProjectDetail` |
| `config.py` | Settings: `color="#8B5CF6"`, `display_name="Project"` |

#### `types/maintenance/` - Maintenance Event Module

| File | Purpose |
|------|---------|
| `handler.py` | Main class - coordinates maintenance operations |
| `calculator.py` | Calculate: Equipment uptime, Parts availability |
| `status_resolver.py` | Rules: If days_overdue > 0 → "delayed" |
| `transformer.py` | Convert raw DB data to `MaintenanceDetailResponse` |
| `schemas.py` | Pydantic models: `Equipment`, `MaintenancePart` |
| `config.py` | Settings: `color="#F59E0B"`, `display_name="Maintenance"` |

#### `types/training/` - Training Event Module

| File | Purpose |
|------|---------|
| `handler.py` | Main class - coordinates training operations |
| `calculator.py` | Calculate: Attendance rate, Completion rate |
| `status_resolver.py` | Rules: If attendance < 80% → "at-risk" |
| `transformer.py` | Convert raw DB data to `TrainingDetailResponse` |
| `schemas.py` | Pydantic models: `Participant`, `TrainingMaterial` |
| `config.py` | Settings: `color="#3B82F6"`, `display_name="Training"` |

---

## 5. `repositories/` - Database Access

**Purpose:** All database operations (CRUD)
```
repositories/
├── __init__.py
├── interfaces/                  # Abstract contracts
│   ├── __init__.py
│   ├── base_repository.py       # IBaseRepository
│   ├── event_repository.py      # IEventRepository
│   └── note_repository.py       # INoteRepository
│
└── pocketbase/                  # PocketBase implementation
    ├── __init__.py
    ├── client.py                # PocketBase HTTP client
    ├── base_repository.py       # Generic CRUD
    ├── event_repository.py      # Event queries
    ├── project_repository.py    # Project + BOM + WO queries
    └── note_repository.py       # Note queries
```

| File | Use Case |
|------|----------|
| `client.py` | Connect to PocketBase, handle authentication |
| `base_repository.py` | Generic: `find_all()`, `find_by_id()`, `create()`, `update()`, `delete()` |
| `event_repository.py` | `get_events_by_year()`, `get_events_by_type()`, `search_events()` |
| `project_repository.py` | `get_project_bom()`, `get_project_work_orders()` |
| `note_repository.py` | `get_notes_by_project()`, `create_note()` |

**Why interfaces?** You can swap PocketBase with PostgreSQL later without changing business logic.

---

## 6. `integrations/` - External APIs

**Purpose:** Connect to external systems (ERP, Inventory, HR)
```
integrations/
├── __init__.py
├── registry.py                  # Integration registry
├── factory.py                   # Creates clients
│
├── base/                        # Base classes
│   ├── __init__.py
│   ├── client_interface.py      # IIntegrationClient
│   ├── base_client.py           # Common HTTP logic
│   ├── circuit_breaker.py       # Prevent cascade failures
│   ├── retry_handler.py         # Retry with backoff
│   └── rate_limiter.py          # Don't overload external API
│
└── clients/                     # Specific integrations
    │
    ├── erp/                     # ERP System
    │   ├── __init__.py
    │   ├── client.py            # ERPClient
    │   ├── adapter.py           # Convert ERP data format
    │   ├── schemas.py           # ERP data models
    │   └── config.py            # ERP connection settings
    │
    ├── inventory/               # Inventory System
    │   ├── __init__.py
    │   ├── client.py            # InventoryClient
    │   ├── adapter.py           # Convert Inventory data format
    │   └── ...
    │
    ├── hr/                      # HR System (for Training)
    │   ├── __init__.py
    │   ├── client.py            # HRClient
    │   └── ...
    │
    └── cmms/                    # Maintenance Management System
        ├── __init__.py
        ├── client.py            # CMMSClient
        └── ...
```

**Which event uses which integration?**

| Event Type | External Systems |
|------------|------------------|
| Project | ERP (orders), Inventory (parts) |
| Maintenance | CMMS (equipment), Inventory (parts) |
| Training | HR (employees), LMS (courses) |

**Why base classes?**
- `circuit_breaker.py` - If ERP is down, stop trying after 5 failures
- `retry_handler.py` - Retry failed requests 3 times
- `rate_limiter.py` - Max 10 requests/second to external API

---

## 7. `schemas/` - Shared Data Models

**Purpose:** Pydantic models used across multiple modules
```
schemas/
├── __init__.py
├── common.py                    # Shared: Pagination, DateRange, StatusEnum
├── calendar.py                  # YearView, MonthView, WeekView, DayView
├── event.py                     # Base EventResponse, EventListResponse
└── note.py                      # NoteCreate, NoteResponse
```

| File | Models |
|------|--------|
| `common.py` | `PaginatedResponse`, `StatusEnum`, `EventTypeEnum` |
| `calendar.py` | `YearViewResponse`, `MonthCard`, `DayEvents` |
| `event.py` | `EventBase`, `EventListItem`, `EventSummary` |
| `note.py` | `NoteCreate`, `NoteResponse`, `NoteCategory` |

**Note:** Event-specific schemas (like `BOMItem`, `WorkOrder`) are in `domain/events/types/project/schemas.py`

---

## 8. `background/` - Background Tasks

**Purpose:** Tasks that run separately from API requests
```
background/
├── __init__.py
├── tasks.py                     # Task definitions
├── scheduler.py                 # Scheduled jobs (cron-like)
└── workers.py                   # Long-running workers
```

| File | Use Case |
|------|----------|
| `tasks.py` | `recalculate_all_statuses()`, `sync_erp_data()`, `generate_report()` |
| `scheduler.py` | Run status check every night at midnight |
| `workers.py` | Real-time sync with external systems |

**Examples:**
- Every night: Check all events and update delayed status
- Every hour: Sync inventory data from ERP
- On demand: Generate PDF report

---

## 9. `cache/` - Caching Layer

**Purpose:** Speed up frequently accessed data
```
cache/
├── __init__.py
├── cache_interface.py           # ICache interface
├── memory_cache.py              # In-memory (simple)
└── redis_cache.py               # Redis (production)
```

**What to cache:**
- Calendar year view (doesn't change often)
- Dashboard statistics
- Event type configurations

---

## 10. `tests/` - Test Suite

**Purpose:** Automated testing
```
tests/
├── __init__.py
├── conftest.py                  # Shared fixtures (mock DB, etc.)
│
├── unit/                        # Fast, isolated tests
│   ├── __init__.py
│   ├── domain/
│   │   └── events/
│   │       ├── test_project_calculator.py
│   │       ├── test_maintenance_status.py
│   │       └── test_training_handler.py
│   ├── repositories/
│   └── integrations/
│
└── integration/                 # Tests with real database
    ├── __init__.py
    ├── test_calendar_api.py
    ├── test_events_api.py
    └── test_external_apis.py
```

---

## 11. `scripts/` - Utility Scripts

**Purpose:** Helper scripts for development
```
scripts/
├── __init__.py
├── create_event_type.py         # Generate new event type scaffold
├── create_integration.py        # Generate new integration scaffold
└── seed_data.py                 # Populate test data
Example:
bashpython scripts/create_event_type.py --name inspection --color "#10B981"
# Creates: domain/events/types/inspection/ with all files
```

---

## Complete Request Flow Example
```
┌─────────────────────────────────────────────────────────────────────────────┐
│  User clicks on Project event "AW-2718.1" in calendar                       │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  1. API Layer: GET /api/v1/events/AW-2718.1/detail                          │
│     File: api/v1/events.py                                                  │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  2. EventManager.get_detail("AW-2718.1")                                    │
│     File: domain/events/manager.py                                          │
│     - Looks up event type from DB → "project"                               │
│     - Gets ProjectHandler from registry                                     │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  3. ProjectHandler.get_detail("AW-2718.1")                                  │
│     File: domain/events/types/project/handler.py                            │
└─────────────────────────────────────────────────────────────────────────────┘
          │                    │                    │
          ▼                    ▼                    ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│ 4a. Repository  │  │ 4b. Calculator  │  │ 4c. ERP Client  │
│ Get base event  │  │ Calculate BOM % │  │ Fetch live data │
│ Get BOM items   │  │ Calculate WO %  │  │ from ERP system │
│ Get Work Orders │  │ Check delays    │  │                 │
└─────────────────┘  └─────────────────┘  └─────────────────┘
          │                    │                    │
          └────────────────────┼────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  5. StatusResolver.resolve()                                                │
│     File: domain/events/types/project/status_resolver.py                    │
│     - Critical BOM items? → DELAYED                                         │
│     - Blocked work orders? → DELAYED                                        │
│     - Otherwise → ON-TRACK                                                  │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  6. Transformer.to_detail_response()                                        │
│     File: domain/events/types/project/transformer.py                        │
│     - Combines all data into ProjectDetailResponse                          │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  7. API returns JSON response to frontend                                   │
│     {                                                                       │
│       "id": "AW-2718.1",                                                    │
│       "status": "delayed",                                                  │
│       "order_info": {...},                                                  │
│       "bom_items": [...],                                                   │
│       "work_orders": [...],                                                 │
│       "metrics": {"bom_completion": 75, "wo_completion": 60}                │
│     }                                                                       │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  8. Frontend displays Project Detail Modal                                  │
└─────────────────────────────────────────────────────────────────────────────┘

Summary Table
FolderResponsibilityChanges Whencore/Framework utilitiesRarely (app-wide settings)api/HTTP routingAdding new endpointsdomain/events/base/InterfacesAdding new capabilities to all eventsdomain/events/types/project/Project logicProject requirements changedomain/events/types/maintenance/Maintenance logicMaintenance requirements changedomain/events/types/training/Training logicTraining requirements changerepositories/Database queriesDatabase schema changesintegrations/External APIsNew external system integrationschemas/Shared modelsAPI response format changesbackground/Scheduled tasksNew background jobscache/CachingPerformance optimizationtests/TestingWith any code change

Is this explanation clear? Would you like me to dive deeper into any specific folder?