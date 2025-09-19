from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime
from typing import Optional

class IncomeCreateSchema(BaseModel):
    amount: Decimal
    description: Optional[str] = None

class IncomeSchema(IncomeCreateSchema):
    id: int
    category: str
    created_at: datetime

    class Config:
        orm_mode = True

class ExpenseCreateSchema(BaseModel):
    amount: Decimal
    description: Optional[str] = None

class ExpenseSchema(ExpenseCreateSchema):
    id: int
    category: str
    created_at: datetime

    class Config:
        orm_mode = True