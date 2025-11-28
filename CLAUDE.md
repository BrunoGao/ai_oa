# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a full-stack FastAPI + Vue3 template designed for enterprise B2B applications (data platforms, AI integration, city services, property management, health management). The project consists of:

- **Backend**: FastAPI-based REST API with PostgreSQL, Redis, and comprehensive enterprise features
- **Frontend**: Vue 3 + Vite + Tailwind CSS + ECharts admin dashboard

## Development Commands

### Backend (FastAPI)

```bash
# Navigate to backend
cd backend

# Install dependencies
pip install -r requirements.txt

# Start development server (with hot reload)
python run.py
# OR
uvicorn app.main:app --reload --host 0.0.0.0 --port 5115

# Database migrations
make db-migrate          # Create new migration (interactive)
make db-upgrade          # Apply migrations
make db-current          # Show current version
make db-history          # Show migration history

# Manual migration commands
alembic revision --autogenerate -m "description"
alembic upgrade head
alembic current
alembic history

# Database initialization
make db-init            # Initialize database with seed data
bash scripts/init_database.sh
python scripts/init_data.py

# Testing
make test              # Run tests with coverage
pytest                 # Run tests
pytest tests/ -v --cov=app

# Code quality
black .                # Format code
ruff check .           # Lint code
mypy .                 # Type checking

# Docker
make docker-build      # Build Docker images
make docker-up         # Start all services
make docker-down       # Stop all services
docker-compose -f docker-compose.dev.yml up -d  # Dev mode with hot reload

# Clean
make clean            # Remove cache files
```

### Frontend (Vue 3)

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev           # Runs on http://localhost:6115 (supports remote access)

# Build for production
npm run build

# Preview production build
npm run preview
```

## Architecture

### Backend Architecture

The backend follows a **layered enterprise architecture** with clear separation of concerns:

```
┌─────────────────────────────────────────────┐
│          API Layer (FastAPI)                │
│  - Routes & Endpoints                       │
│  - Request/Response handling                │
│  - Dependency Injection                     │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│         Service Layer                       │
│  - Business Logic                           │
│  - Orchestration                            │
│  - Transaction Management                   │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│         Data Layer                          │
│  - CRUD Base (Repository Pattern)           │
│  - Database Models (SQLAlchemy)             │
│  - Multi-tenant Support                     │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│    Infrastructure                           │
│  - PostgreSQL (psycopg async driver)        │
│  - Redis (caching, sessions)                │
│  - External Services (HTTP, LLM clients)    │
└─────────────────────────────────────────────┘
```

#### Core Architectural Patterns

1. **BaseDBModel Pattern**: All models inherit from `BaseDBModel` or `TenantBaseModel` which provides:
   - Automatic audit fields (`create_user`, `create_user_id`, `create_time`, `update_user`, `update_user_id`, `update_time`)
   - Soft delete support (`is_deleted`)
   - Multi-tenant isolation (`org_id` in `TenantBaseModel`)

2. **Repository Pattern**: Use `CRUDBase` and `TenantCRUDBase` from `app/db/crud_base.py`:
   - Provides standard CRUD operations
   - Automatic soft delete filtering
   - Built-in pagination
   - Multi-tenant data isolation

3. **Dependency Injection**: Located in `app/api/deps.py`:
   - `get_db()`: Database session management
   - `get_current_user()`: JWT authentication
   - `require_permission()`: Permission-based authorization
   - `require_role()`: Role-based authorization

4. **Unified Response Format**: All API responses use `app/core/response.py`:
   ```python
   {
     "code": 0,
     "message": "ok",
     "data": {...},
     "trace_id": "uuid"
   }
   ```
   Use `success()`, `error()`, or `paginated_success()` functions.

5. **Exception Handling**: Custom exceptions in `app/core/exceptions.py`:
   - All exceptions automatically converted to unified response format
   - Includes trace_id for debugging
   - Production mode hides internal error details

### Authentication & Authorization (RBAC)

The system implements **Role-Based Access Control** with multi-tenant support:

```
Organization (多租户/企业)
    ↓
User (用户)
    ↓ many-to-many
Role (角色)
    ↓ many-to-many
Permission (权限)
```

**Key files**:
- `app/models/user.py`: User, Role, Permission, Organization models
- `app/core/security.py`: JWT utilities, password hashing
- `app/api/deps.py`: Authentication dependencies
- `app/api/v1/endpoints/auth.py`: Login, register, token refresh endpoints

**Authentication flow**:
1. User logs in → receives `access_token` and `refresh_token`
2. Client includes token in header: `Authorization: Bearer {access_token}`
3. Middleware validates token and injects `current_user`
4. Use `require_permission()` or `require_role()` for authorization

### Logging & Observability

**Structured logging** using loguru (`app/core/logging.py`):
- Automatic injection of `request_id`, `user_id`, `org_id`
- Separate access logs and application logs
- Log rotation (10MB files, 30-day retention)
- Context-aware logging via middleware

**Request tracking** (`app/core/middleware.py`):
- Auto-generates request_id for each request
- Records request duration
- Adds `X-Request-ID` and `X-Process-Time` headers

**Audit logging** (`app/services/audit.py`):
- Records who, when, what, where for critical operations
- Tracks data changes (before/after)
- Includes IP and User-Agent

### External Service Integration

**HTTP Client** (`app/clients/http.py`):
- Built on httpx with automatic retry (exponential backoff)
- Timeout control
- trace_id propagation
- Unified error handling

**LLM Client** (`app/clients/llm.py`):
- Supports OpenAI, OpenRouter, Ollama, DeepSeek, Qwen
- Standardized interface for all providers
- Streaming support

## Adding New Features

### Adding a New Model

1. Create model in `app/models/`:
```python
from app.db.base import TenantBaseModel
from sqlalchemy.orm import Mapped, mapped_column

class Example(TenantBaseModel):
    __tablename__ = "examples"

    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(String(500))
```

2. Import in `app/models/__init__.py`

3. Create migration:
```bash
make db-migrate  # Enter description when prompted
make db-upgrade
```

### Adding a New API Endpoint

1. Create repository (if needed):
```python
# app/services/example.py
from app.db.crud_base import TenantCRUDBase
from app.models.example import Example

class ExampleRepository(TenantCRUDBase[Example]):
    pass

example_repo = ExampleRepository(Example)
```

2. Create endpoint:
```python
# app/api/v1/endpoints/examples.py
from fastapi import APIRouter, Depends
from app.api.deps import CurrentUser, get_db
from app.core.response import success, paginated_success

router = APIRouter()

@router.get("/")
async def list_examples(
    current_user: CurrentUser,
    page: int = 1,
    page_size: int = 20,
    db: AsyncSession = Depends(get_db),
):
    items = await example_repo.get_multi(
        db=db,
        org_id=current_user.org_id,
        page=page,
        page_size=page_size,
    )
    total = await example_repo.count(db=db, org_id=current_user.org_id)
    return paginated_success(items=[i.to_dict() for i in items], total=total, page=page, page_size=page_size)
```

3. Register route in `app/api/v1/__init__.py`:
```python
from app.api.v1.endpoints import examples
api_router.include_router(examples.router, prefix="/examples", tags=["Examples"])
```

### Frontend: Adding a New Page

1. Create view in `frontend/src/views/NewPage.vue`
2. Add route in `frontend/src/router/index.js`
3. Add navigation item in `frontend/src/components/layout/Sidebar.vue`

## Important Notes

### Database

- **Always use async sessions**: `AsyncSession` from `app/db/session.py`
- **Never hard delete**: Use soft delete via `is_deleted` field
- **Multi-tenant isolation**: Always filter by `org_id` for tenant models
- **Audit fields**: Repository methods automatically populate audit fields
- **Migration naming**: Uses date-based format `V{YYYY}_{MM}_{DD}_{HH}{MM}__{description}`

### Security

- **Production SECRET_KEY**: Change default in `.env` for production
- **CORS**: Restrict `ALLOWED_ORIGINS` in production (default is `*` for development)
- **Token expiry**: Default is 30 minutes, configured via `ACCESS_TOKEN_EXPIRE_MINUTES`
- **Password hashing**: Uses bcrypt via passlib

### Code Style

- **Type hints**: Use Python type hints throughout (enforced by mypy)
- **Async/await**: Use async for all I/O operations
- **Import style**: Absolute imports from `app.`
- **Formatting**: Use `black` for Python, default Prettier for Vue/JS

### Environment Variables

Backend configuration via `.env` (copy from `.env.example`):
- Database: PostgreSQL connection (psycopg async driver)
- Redis: Cache and session storage
- Security: JWT secret, token expiry
- Logging: Level and file location
- CORS: Allowed origins

### API Documentation

- Swagger UI: http://localhost:5115/docs
- ReDoc: http://localhost:5115/redoc

### Health Checks

- Basic: `/api/v1/health/`
- Database: `/api/v1/health/db`
- Redis: `/api/v1/health/redis`
- Full system: `/api/v1/health/full`

### Known Patterns

1. **All tenant-scoped operations** require passing `org_id` to repository methods
2. **Audit fields** are automatically populated when using repository `create`/`update`/`soft_delete` methods with `current_user` and `current_user_id` parameters
3. **Request context** is automatically available in logs via middleware
4. **Error responses** automatically include `trace_id` for debugging
5. **Pagination** is built into repository `get_multi()` method

### Testing

- Tests located in `backend/tests/`
- Use pytest with async support
- Test files should match pattern `test_*.py`
- Run with coverage reporting via `make test`
