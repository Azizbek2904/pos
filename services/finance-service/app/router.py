from typing import List, Any, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
import uuid
from . import schemas, crud
from .db import get_db

router = APIRouter()

@router.post("/categories", response_model=schemas.ExpenseCategoryRead)
def create_category(
    *,
    db: Session = Depends(get_db),
    category_in: schemas.ExpenseCategoryCreate
) -> Any:
    return crud.finance_crud.create_category(db, obj_in=category_in)

@router.get("/categories/{company_id}", response_model=List[schemas.ExpenseCategoryRead])
def get_categories(
    company_id: uuid.UUID,
    db: Session = Depends(get_db)
) -> Any:
    return crud.finance_crud.get_categories(db, company_id=company_id)

@router.post("/expenses", response_model=schemas.ExpenseRead)
def create_expense(
    *,
    db: Session = Depends(get_db),
    expense_in: schemas.ExpenseCreate
) -> Any:
    return crud.finance_crud.create_expense(db, obj_in=expense_in)

@router.get("/expenses/{company_id}", response_model=List[schemas.ExpenseRead])
def get_expenses(
    company_id: uuid.UUID,
    branch_id: Optional[uuid.UUID] = None,
    db: Session = Depends(get_db)
) -> Any:
    return crud.finance_crud.get_expenses(db, company_id=company_id, branch_id=branch_id)

@router.post("/pl/snapshot/{branch_id}", response_model=schemas.ProfitLossSnapshotRead)
def create_pl_snapshot(
    branch_id: uuid.UUID,
    company_id: uuid.UUID,
    period_start: datetime,
    period_end: datetime,
    db: Session = Depends(get_db)
) -> Any:
    return crud.finance_crud.create_pl_snapshot(
        db, 
        branch_id=branch_id, 
        company_id=company_id, 
        period_start=period_start, 
        period_end=period_end
    )
