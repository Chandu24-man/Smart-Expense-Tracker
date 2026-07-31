# Smart Expense Tracker API

A lightweight, modern RESTful API built with **FastAPI** and **Pydantic** for managing personal expenses with local JSON storage and auto-incrementing ID management.

---

## Features

- ➕ **Add Expenses**: Record new expenses with title, positive amount, category, and date.
- 📋 **View Expenses**: Retrieve all expenses or filter by category.
- 📊 **Expense Totals**: Calculate aggregate totals globally or for a specific category.
- 🗑️ **Delete Expenses**: Remove expenses by unique ID.
- ✔️ **Data Validation**: Strict input validation using Pydantic schemas.
- 💾 **JSON Persistence**: File-based storage automatically initialized in `src/data.json`.
- 📖 **Interactive API Docs**: Built-in Swagger UI (`/docs`) and ReDoc (`/redoc`).
- 🧪 **Automated Testing**: Fully isolated test suite using `pytest` and `FastAPI TestClient`.

---

## Folder Structure

```
Smart Expense/
├── src/
│   ├── __init__.py      # Package initialization and exports
│   ├── data.json        # Auto-created local JSON database
│   ├── main.py          # FastAPI application entry point
│   ├── models.py        # Pydantic Expense and ExpenseCreate schemas
│   ├── routes.py        # REST API endpoints (APIRouter)
│   └── storage.py       # Persistence layer & JSON CRUD operations
├── tests/
│   ├── conftest.py      # Pytest fixtures and isolated storage setup
│   └── test_expenses.py # Unit & API integration tests
├── README.md            # Project documentation
└── requirements.txt     # Python package dependencies
```

---

## Installation

1. **Clone or download the repository.**
2. **(Optional) Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Server

Start the development server with live reload:

```bash
uvicorn src.main:app --reload
```

Once running, access the interactive API documentation:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## Running the Tests

Execute the automated pytest suite:

```bash
pytest
```

Each test runs in complete isolation using pytest fixtures that substitute the JSON storage with a temporary file per test run.

---

## API Endpoints & Example Requests

### 1. Add Expense
- **Endpoint**: `POST /expenses`
- **Status Code**: `201 Created`
- **Request Body**:
  ```json
  {
    "title": "Grocery Shopping",
    "amount": 45.75,
    "category": "Food",
    "date": "2026-07-31"
  }
  ```
- **Response**:
  ```json
  {
    "id": 1,
    "title": "Grocery Shopping",
    "amount": 45.75,
    "category": "Food",
    "date": "2026-07-31"
  }
  ```

### 2. Get All Expenses
- **Endpoint**: `GET /expenses`
- **Response**:
  ```json
  [
    {
      "id": 1,
      "title": "Grocery Shopping",
      "amount": 45.75,
      "category": "Food",
      "date": "2026-07-31"
    }
  ]
  ```

### 3. Filter Expenses by Category
- **Endpoint**: `GET /expenses?category=Food`
- **Query Parameter**: `category=Food`
- **Response**:
  ```json
  [
    {
      "id": 1,
      "title": "Grocery Shopping",
      "amount": 45.75,
      "category": "Food",
      "date": "2026-07-31"
    }
  ]
  ```

### 4. Get Total Amount (All Expenses)
- **Endpoint**: `GET /expenses/total`
- **Response**:
  ```json
  {
    "total": 45.75
  }
  ```

### 5. Get Total Amount by Category
- **Endpoint**: `GET /expenses/total?category=Food`
- **Response**:
  ```json
  {
    "category": "Food",
    "total": 45.75
  }
  ```

### 6. Delete Expense by ID
- **Endpoint**: `DELETE /expenses/{expense_id}`
- **Example**: `DELETE /expenses/1`
- **Response**:
  ```json
  {
    "message": "Expense with ID 1 deleted successfully."
  }
  ```

---

## Assumptions Made

1. **Storage Mechanics**: A local JSON file (`src/data.json`) acts as the single source of truth. The application automatically initializes `src/data.json` if it does not exist.
2. **Auto-Incrementing IDs**: Unique integer IDs start at `1` and auto-increment based on the maximum existing ID in `data.json`.
3. **Category Matching**: Category filtering and category total calculations are case-insensitive (`Food` matches `food`).
4. **Data Validation**:
   - `amount` must strictly be greater than zero (`> 0`).
   - `title` and `category` cannot be empty or contain only whitespace.
   - `date` must conform to ISO 8601 date string standards (`YYYY-MM-DD`).
5. **Test Isolation**: Tests patch the file system path in `src.storage` to use temporary JSON files so that production data in `src/data.json` is never mutated during testing.
