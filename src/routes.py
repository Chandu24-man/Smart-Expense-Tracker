from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query, status

from src.models import Expense, ExpenseCreate
from src.storage import (
    add_expense,
    calculate_total,
    calculate_total_by_category,
    delete_expense,
    filter_by_category,
    get_all_expenses,
)

router = APIRouter()


@router.post(
    "/expenses",
    response_model=Expense,
    status_code=status.HTTP_201_CREATED,
    summary="Add a new expense",
)
def create_expense(expense: ExpenseCreate) -> Expense:
    """
    Add a new expense.
    Returns the created expense with its auto-incremented ID.
    """
    try:
        return add_expense(expense)
    except Exception as err:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(err)
        )


@router.get(
    "/expenses/total",
    summary="Get total amount of expenses",
)
def get_expense_total(
    category: Optional[str] = Query(
        None, description="Optional category to calculate total for"
    )
) -> dict:
    """
    Return total amount of all expenses, or total for a specific category if provided.
    """
    if category and category.strip():
        total = calculate_total_by_category(category)
        return {"category": category, "total": total}

    total = calculate_total()
    return {"total": total}


@router.get(
    "/expenses",
    response_model=List[Expense],
    summary="Get all expenses or filter by category",
)
def read_expenses(
    category: Optional[str] = Query(
        None, description="Optional category filter"
    )
) -> List[Expense]:
    """
    Return all expenses, or expenses filtered by category if provided.
    """
    if category and category.strip():
        return filter_by_category(category)
    return get_all_expenses()


@router.delete(
    "/expenses/{expense_id}",
    summary="Delete an expense by ID",
)
def remove_expense(expense_id: int) -> dict:
    """
    Delete an expense by its ID.
    Returns 404 if the expense is not found.
    """
    if expense_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid expense ID. ID must be greater than 0."
        )

    deleted = delete_expense(expense_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with ID {expense_id} not found."
        )

    return {"message": f"Expense with ID {expense_id} deleted successfully."}
