# AI Notes & Development Transparency

This document details the extent of AI assistance, manual validations, and design choices made during the development of the **Smart Expense Tracker API**.

---

## 1. AI-Assisted Components

AI was utilized for rapid prototyping, boilerplate generation, and structured code drafting:
- **Pydantic Schemas (`src/models.py`)**: Drafted model declarations and field validation logic for `Expense` and `ExpenseCreate`.
- **JSON Storage Module (`src/storage.py`)**: Generated core helper functions (`load_expenses`, `save_expenses`, `add_expense`, `delete_expense`, calculation functions).
- **FastAPI Endpoints (`src/routes.py` & `src/main.py`)**: Drafted REST API route signatures, HTTP response status codes, and Swagger UI configurations.
- **Pytest Test Suite (`tests/`)**: Generated test cases and the initial isolated storage fixture concept.
- **Documentation**: Generated `README.md` and `requirements.txt`.

---

## 2. Manually Reviewed, Modified, & Validated Code

The following critical areas were manually reviewed, refined, or modified:

1. **Pydantic V2 Syntax & Date Type Disambiguation**:
   - Refactored `src/models.py` to use explicit Pydantic v2 `@field_validator` syntax and imported `datetime` (`datetime.date`) to eliminate namespace collisions between the field name `date` and the class scope type annotation.
2. **Date Serialization**:
   - Implemented custom dictionary conversion logic (`_expense_to_dict`) in `src/storage.py` to ensure `datetime.date` objects properly serialize into ISO format (`YYYY-MM-DD`) when writing to `src/data.json`.
3. **Route Precedence**:
   - Ensured `/expenses/total` is registered before `/expenses/{expense_id}` in `src/routes.py` to prevent FastAPI path collision where `"total"` could be parsed as an integer ID.
4. **Test Isolation**:
   - Refined `tests/conftest.py` using `pytest.fixture(autouse=True)` with `monkeypatch` to redirect `storage.DATA_FILE` to `tmp_path`, guaranteeing 100% test isolation without modifying `src/data.json`.
5. **Input Sanitization**:
   - Enhanced non-empty validation for `title` and `category` using `.strip()` to reject whitespace-only strings.

---

## 3. Unused AI Suggestions & Rationale

1. **Database / ORM Integration (SQLAlchemy / SQLite)**:
   - *Suggestion*: AI recommended using SQLite with SQLAlchemy or SQLModel for indexing and persistence.
   - *Decision*: **Rejected.** The project specification strictly required flat JSON file storage (`src/data.json`).
2. **Including `id` in POST Request Body**:
   - *Suggestion*: AI initially defined a single `Expense` model requiring an `id` integer in `POST /expenses`.
   - *Decision*: **Modified.** Introduced `ExpenseCreate` without `id` for client requests, ensuring `id` is exclusively auto-incremented by `storage.py`.
3. **Over-Engineering (JWT Auth & CORS Middleware)**:
   - *Suggestion*: AI suggested adding security middleware and authentication protocols.
   - *Decision*: **Omitted.** Kept the codebase lightweight, modular, and focused strictly on the core expense management requirements.
