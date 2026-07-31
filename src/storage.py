import json
from datetime import date
from pathlib import Path
from typing import List, Optional, Union

from src.models import Expense, ExpenseCreate

# Path to the JSON data file stored in the same directory as storage.py
DATA_FILE = Path(__file__).parent / "data.json"


def _expense_to_dict(expense: Union[Expense, ExpenseCreate]) -> dict:
    """Helper to convert an Expense or ExpenseCreate model into a JSON-serializable dictionary."""
    if hasattr(expense, "model_dump"):
        return expense.model_dump(mode="json")
    elif hasattr(expense, "dict"):
        d = expense.dict()
        if isinstance(d.get("date"), date):
            d["date"] = d["date"].isoformat()
        return d
    return {
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "date": expense.date.isoformat() if isinstance(expense.date, date) else str(expense.date)
    }


def load_expenses() -> List[Expense]:
    """
    Load all expenses from data.json.
    Automatically creates data.json with an empty list if it does not exist.
    """
    if not DATA_FILE.exists():
        save_expenses([])
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                return []
            return [Expense(**item) for item in data]
    except (json.JSONDecodeError, Exception):
        return []


def save_expenses(expenses: List[Expense]) -> None:
    """
    Save a list of Expense objects to data.json.
    """
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    serialized = [_expense_to_dict(e) for e in expenses]
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(serialized, f, indent=4, ensure_ascii=False)


def add_expense(expense: Union[ExpenseCreate, Expense, dict]) -> Expense:
    """
    Add a new expense with an auto-incrementing ID.
    Accepts an ExpenseCreate instance, Expense instance, or a dictionary.
    Returns the created Expense.
    """
    expenses = load_expenses()
    next_id = max([e.id for e in expenses if e.id is not None], default=0) + 1

    if isinstance(expense, (Expense, ExpenseCreate)):
        expense_data = _expense_to_dict(expense)
        expense_data["id"] = next_id
        new_expense = Expense(**expense_data)
    elif isinstance(expense, dict):
        expense_data = dict(expense)
        expense_data["id"] = next_id
        new_expense = Expense(**expense_data)
    else:
        raise ValueError("Invalid expense object provided.")

    expenses.append(new_expense)
    save_expenses(expenses)
    return new_expense


def get_all_expenses() -> List[Expense]:
    """
    Retrieve all expenses stored in data.json.
    """
    return load_expenses()


def filter_by_category(category: str) -> List[Expense]:
    """
    Filter expenses by category (case-insensitive).
    """
    if not category:
        return []
    target_cat = category.strip().lower()
    return [e for e in load_expenses() if e.category.strip().lower() == target_cat]


def calculate_total() -> float:
    """
    Calculate total sum of all expenses.
    """
    expenses = load_expenses()
    return round(sum(e.amount for e in expenses), 2)


def calculate_total_by_category(category: str) -> float:
    """
    Calculate total sum of expenses for a specific category (case-insensitive).
    """
    matching_expenses = filter_by_category(category)
    return round(sum(e.amount for e in matching_expenses), 2)


def delete_expense(expense_id: int) -> bool:
    """
    Delete an expense by its ID.
    Returns True if an expense was found and deleted, False otherwise.
    """
    expenses = load_expenses()
    initial_count = len(expenses)
    updated_expenses = [e for e in expenses if e.id != expense_id]

    if len(updated_expenses) == initial_count:
        return False  # Expense ID not found

    save_expenses(updated_expenses)
    return True
