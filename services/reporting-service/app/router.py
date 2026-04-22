from typing import List, Any, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
import uuid
from . import schemas, crud
from .db import get_db

router = APIRouter()

@router.get("/daily-summary/{company_id}", response_model=List[schemas.DailySalesSummaryRead])
def get_daily_summaries(
    company_id: uuid.UUID,
    branch_id: Optional[uuid.UUID] = None,
    register_id: Optional[uuid.UUID] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db)
) -> Any:
    return crud.reporting_crud.get_daily_summary(
        db, 
        company_id=company_id, 
        branch_id=branch_id, 
        register_id=register_id,
        start_date=start_date, 
        end_date=end_date
    )

@router.get("/product-performance/{company_id}", response_model=List[schemas.ProductPerformanceRead])
def get_product_performance(
    company_id: uuid.UUID,
    product_id: Optional[uuid.UUID] = None,
    db: Session = Depends(get_db)
) -> Any:
    return crud.reporting_crud.get_product_performance(
        db, 
        company_id=company_id, 
        product_id=product_id
    )

@router.get("/stock-status/{company_id}")
def get_stock_status(
    company_id: uuid.UUID,
    branch_id: Optional[uuid.UUID] = None,
    db: Session = Depends(get_db)
):
    return crud.reporting_crud.get_stock_status(
        db, 
        company_id=company_id, 
        branch_id=branch_id
    )

@router.get("/debt-summary/{company_id}")
def get_debt_summary(
    company_id: uuid.UUID,
    branch_id: Optional[uuid.UUID] = None,
    db: Session = Depends(get_db)
):
    return crud.reporting_crud.get_debt_summary(
        db, 
        company_id=company_id, 
        branch_id=branch_id
    )
