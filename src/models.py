import datetime
from pydantic import BaseModel, Field, field_validator


class ExpenseCreate(BaseModel):
    title: str = Field(..., description="Title of the expense")
    amount: float = Field(..., gt=0, description="Amount spent, must be greater than 0")
    category: str = Field(..., description="Category of the expense")
    date: datetime.date = Field(..., description="Date of the expense")

    @field_validator("title", "category")
    @classmethod
    def validate_non_empty(cls, value: str) -> str:
        if not value or not value.strip():
            raise ValueError("Field cannot be empty")
        return value.strip()

    @field_validator("amount")
    @classmethod
    def validate_amount(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("Amount must be greater than 0")
        return value


class Expense(ExpenseCreate):
    id: int = Field(..., description="Unique identifier of the expense")
