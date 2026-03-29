# Salary Management API

A RESTful API for managing employee records, calculating salary deductions, and retrieving salary metrics. Built with Python and FastAPI, following a strict Test-Driven Development (TDD) workflow.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.13 |
| Framework | FastAPI |
| ORM | SQLAlchemy |
| Database | SQLite |
| Validation | Pydantic v2 |
| Server | Uvicorn |
| Testing | pytest + httpx |
| Config | python-dotenv |

---

## Project Structure

```
app/
├── main.py          # FastAPI app entry point
├── database.py      # SQLAlchemy engine, session, and get_db dependency
├── models/          # SQLAlchemy DB models
├── schemas/         # Pydantic request/response schemas
├── routers/         # API route handlers
├── services/        # Business logic layer
tests/
├── conftest.py      # Shared pytest fixtures and test DB setup
├── test_health.py   # Health check tests
.env.example         # Environment variable template
requirements.txt
```

---

## Getting Started

### Prerequisites

- Python 3.13
- pip

### 1. Clone the repository

```bash
git clone <repo-url>
cd <repo-folder>
```
### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

```bash
cp .env.example .env
```

Edit `.env` if needed (defaults work out of the box for SQLite):

```env
DATABASE_URL=sqlite:///./salary_management.db
```

### 4. Run the API server

**Development (with auto-reload):**
```bash
uvicorn app.main:app --reload
```

**Production:**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

API will be available at: `http://localhost:8000`  
Interactive docs (Swagger UI): `http://localhost:8000/docs`

---

## Running Tests

**Run all tests:**
```bash
pytest -v
```

**Run with coverage report:**
```bash
pytest --cov=app --cov-report=term-missing -v
```

**Run a specific test file:**
```bash
pytest tests/test_employees.py -v
```

**Run a specific test class:**
```bash
pytest tests/test_employees.py::TestCreateEmployee -v
```

**Run all tests and generate an HTML report:**
```bash
pytest --html=report.html
```

**Run tests with coverage and generate terminal and HTML coverage reports:**
```bash
pytest --cov=app --cov-report=term-missing --cov-report=html
```

The HTML coverage report will be available in the `htmlcov/` directory. Open `htmlcov/index.html` in your browser to view detailed coverage.

---

> Tests use an in-memory SQLite database — no setup required, fully isolated per test.

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///./salary_management.db` | SQLAlchemy database connection string |

---

## Implementation Details — AI Usage

**Tool used:** GitHub Copilot (free tier) — powered by **Claude Haiku 4.5**

I used AI as a coding assistant to accelerate development and validate ideas.  
All architectural decisions, trade-offs, and final implementations were reviewed and controlled by me.

---

## Approach & Philosophy

- Followed TDD (Test-Driven Development) strictly:
  - RED → Write failing test
  - GREEN → Implement minimal code
  - REFACTOR → Improve structure and readability
- Focused on clean architecture, separation of concerns, and production readiness
- Prioritized business-critical logic (salary calculation) with higher test coverage
- Treated AI as a suggestion engine, not a source of truth

---

## AI Limitations & Corrections

- AI suggested generating full structure upfront → violates TDD → corrected to RED-first approach  
- Missed multiple edge cases in CRUD and metrics → manually identified and added  
- Suggested unnecessary tests (e.g., UUID uniqueness) → removed as low-value  
- Did not handle case-insensitive logic → explicitly implemented and tested  
- Over-generated boilerplate → simplified for maintainability  

---

## Architectural Decisions

- Adopted layered architecture:
  - `routers` → API layer (thin controllers)
  - `services` → business logic
  - `models` → database layer
  - `schemas` → validation and serialization
- Ensured loose coupling and high cohesion
- Kept routers minimal to avoid fat controllers
- Designed system to be extensible for:
  - authentication
  - caching
  - scaling

---

## Testing Strategy

- Used pytest with TDD approach
- Covered:
  - Happy paths
  - Validation errors
  - Edge cases
  - Failure scenarios
- Used fixtures for database isolation
- Ensured all responses follow a standard ApiResponse envelope

---

## 1. Planning & Tech Stack

**Prompt:**
> "Read all requirements. Let's go step by step — proper naming convention, folder structure, OOP principles, maintainability, readability, extensibility. I want production-ready code with TDD followed."

**What I decided:**
- Chose Python + FastAPI + SQLAlchemy + pytest
- Enforced layered folder structure with clear separation
- Followed strict TDD commit strategy (RED → GREEN → REFACTOR)
- Removed prematurely generated files (`models.py`, `schemas.py`) to align with TDD phases

---

## 2. Environment Configuration

**Prompt:**
> "Is it possible to store the database connection string in an env file?"

**What I decided:**
- Used `python-dotenv` with `.env`, `.env.example`, and `.gitignore`
- Added fallback database configuration for easier local setup
- Ensured environment-based configuration for production readiness

---

## 3. API Response Structure

**Prompt:**
> "Create a central response body with data and errors, with status enums. Make sure it supports Swagger UI properly."

**What I decided:**
- Used a single unified response structure
- Rejected separate success/error models to simplify client handling
- Retained `status` field for consistency (especially DELETE cases)
- Used `Generic[T]` for strong typing and Swagger compatibility

---

## 4. Employee CRUD Test Cases

**Prompt:**
> "Generate comprehensive test cases for Employee CRUD endpoints following TDD..."

**What I reviewed and decided:**
- Added missing edge cases:
  - whitespace trimming
  - empty update (no-op)
  - double delete
  - isolation between records
  - decimal salary handling
- Replaced invalid integer IDs with UUID format
- Removed unnecessary UUID uniqueness test
- Ensured strict validation of ApiResponse envelope

---

## 5. Salary Calculation Test Cases (High-Risk Logic)

**Prompt:**
> "Write RED phase test cases for salary calculation..."

**What I reviewed and decided:**
- Covered core rules:
  - India → 10%
  - US → 12%
  - Others → 0%
- Added critical edge cases:
  - zero salary
  - case-insensitive country handling
  - response correctness (employee_id validation)
- Treated this as financial logic with highest test priority

---

## 6. Salary Metrics Test Cases

**Prompt:**
> "Write RED phase test cases for salary metrics endpoints..."

**What I reviewed and decided:**
- Added:
  - zero salary inclusion
  - single employee case
  - case-insensitive filtering
- Ensured:
  - consistent API response format
  - correct error handling
- Added advanced robustness tests:
  - large dataset handling
  - rounding and precision validation
  - simulated database failures

---

## Performance Considerations

- Used SQL aggregation (`MIN`, `MAX`, `AVG`) instead of Python loops
- Avoided unnecessary data loading
- Designed endpoints to scale with larger datasets

---

## Error Handling & Resilience

- Standardized API response format across all endpoints
- Used proper HTTP status codes for all scenarios
- Handled:
  - database failures
  - invalid inputs
  - missing resources gracefully

---

## Code Quality

- High test coverage across business logic
- Clean, readable, and maintainable code
- Strong separation of concerns
- Consistent API design

---

## Additional AI Prompts Used

- "Refactor: Move repeated validators/utilities to a shared module..."
- "Add code updates to cover additional cases..."
- "What are the best practices for FastAPI, SQLAlchemy, and Pydantic in a production API?"

---

## Future Improvements

- Add authentication and authorization (JWT/OAuth)
- Introduce caching (e.g., Redis) for metrics endpoints
- Implement pagination and filtering for scalability and optimize aggregation queries
- Add logging and monitoring
- Add rate limiting for API protection
- UUIDv7 for IDs → improved index performance
- Use ISO country codes → consistency and faster queries
- Add timestamps (`created_at`, `updated_at`) → auditing and analytics
- Database normalization → reduce redundancy

