import uuid
from typing import Optional, List
from pydantic import BaseModel, condecimal
from datetime import datetime

class ExpenseCategoryBase(BaseModel):
    name_uz: str
    name_ru: str
    is_recurring: bool = False
    company_id: uuid.UUID

class ExpenseCategoryCreate(ExpenseCategoryBase):
    pass

class ExpenseCategoryRead(ExpenseCategoryBase):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True

class ExpenseBase(BaseModel):
    branch_id: uuid.UUID
    category_id: uuid.UUID
    amount: float
    description: Optional[str] = None
    expense_date: Optional[datetime] = None
    payment_method: str = "cash"
    company_id: uuid.UUID

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseRead(ExpenseBase):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True

class ProfitLossSnapshotRead(BaseModel):
    id: uuid.UUID
    branch_id: uuid.UUID
    period_start: datetime
    period_end: datetime
    total_revenue: float
    total_cogs: float
    total_expenses: float
    net_profit: float
    company_id: uuid.UUID

    class Config:
        from_attributes = True
