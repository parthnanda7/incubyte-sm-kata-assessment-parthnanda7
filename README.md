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

> Tests use an in-memory SQLite database — no setup required, fully isolated per test.

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///./salary_management.db` | SQLAlchemy database connection string |

---

## Development Approach

This project follows a strict **Red → Green → Refactor** TDD cycle:

1. **Red** — Write failing tests that describe the expected behaviour
2. **Green** — Write the minimal implementation to make tests pass
3. **Refactor** — Clean up while keeping all tests green

Each cycle maps to a dedicated commit, making the evolution of the codebase fully traceable through git history.

---

## Implementation Details — AI Usage

**Tool used:** GitHub Copilot (free tier) — powered by **Claude Haiku 4.5**

I used AI as a coding assistant to move faster and validate decisions. I provided the direction and reviewed every output before accepting it.

---

### 1. Planning & Tech Stack

**Prompt:**
> "Read all requirements. Let's go step by step — proper naming convention, folder structure, OOP principles, maintainability, readability, extensibility. I want production-ready code with TDD followed."

**What I decided:**
- Chose Python + FastAPI + SQLAlchemy + pytest as the stack
- Insisted on a layered folder structure (`routers`, `services`, `models`, `schemas`) with clean separation of concerns
- Enforced one commit per TDD phase (RED → GREEN → REFACTOR) instead of doing everything at once
- Removed `models.py` and `schemas.py` from the setup commit — AI added them upfront, but they belong in the GREEN phase

---

### 2. Environment Configuration

**Prompt:**
> "Is it possible to store the database connection string in an env file?"

**What I decided:**
- Accepted the `python-dotenv` suggestion with `.env`, `.env.example`, and `.gitignore`
- Added a fallback default value in `database.py` so the app runs without manual `.env` setup

---

### 3. API Response Structure

**Prompt:**
> "Create a central response body with data and errors, with status enums. Make sure it supports Swagger UI properly."

**What I decided:**
- Rejected separate `SuccessResponse` / `ErrorResponse` classes — one consistent shape is better for clients
- Kept `status` field after questioning it — needed for cases like DELETE where `data` is null on success
- Used `Generic[T]` so Swagger renders a fully typed schema per endpoint

---

### 4. Employee CRUD Test Cases

**Prompt:**
> "Generate comprehensive test cases for Employee CRUD endpoints following TDD. Cover happy path, validation errors, edge cases, and make sure all responses match the standard ApiResponse envelope."

**What I reviewed and decided:**
- AI generated basic CRUD tests but missed several edge cases — I added: whitespace trimming on name, empty body update (no-op), double delete, deleting one employee doesn't affect others, decimal salary
- AI used integer IDs (e.g. `999`) in not-found tests — I replaced with UUID format (`00000000-0000-0000-0000-000000000000`) since we decided to use UUID as employee ID
- AI added a test for unique ID assignment — I removed it, UUID uniqueness is guaranteed by the algorithm so testing it adds no value
- Verified all tests correctly check the `ApiResponse` envelope (`status`, `data`, `error`) for both success and error cases

---

### 5. Salary Calculation Test Cases

**Prompt:**
> "Write RED phase test cases for the salary calculation endpoint. Country-based TDS: India 10%, United States 12%, others no deduction."

**What I reviewed and decided:**
- AI covered the main happy path and not-found cases
- I identified and added: `employee_id` value assertion (not just key presence), zero salary edge case (TDS and net both 0), case-insensitive country matching (`"india"` and `"united states"` should apply correct deduction rules)

---

### 6. Salary Metrics Test Cases

**Prompt:**
> "Write RED phase test cases for salary metrics endpoints: country min/max/avg, job title avg, all edge cases (case insensitivity, no employees, zero salary, single employee, standard envelope)."

**What I reviewed and decided:**
- AI generated the main tests for country/job metrics and not-found cases
- I added edge cases: zero salary included in stats, single employee (min = max = avg), case-insensitive matching for both country and job title
- Ensured all responses use the standard ApiResponse envelope and error codes
- Added further edge cases: large dataset handling, precision/rounding validation, and simulated database failure for robustness