from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid
from . import schemas, crud
from .db import get_db

router = APIRouter()

@router.post("/", response_model=schemas.CustomerRead)
def create_customer(
    *,
    db: Session = Depends(get_db),
    customer_in: schemas.CustomerCreate
) -> Any:
    return crud.customer_crud.create(db, obj_in=customer_in)

@router.get("/{customer_id}", response_model=schemas.CustomerRead)
def get_customer(
    customer_id: uuid.UUID,
    db: Session = Depends(get_db)
) -> Any:
    customer = crud.customer_crud.get(db, id=customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@router.get("/company/{company_id}", response_model=List[schemas.CustomerRead])
def get_customers(
    company_id: uuid.UUID,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
) -> Any:
    return crud.customer_crud.get_multi(db, company_id=company_id, skip=skip, limit=limit)

@router.put("/{customer_id}", response_model=schemas.CustomerRead)
def update_customer(
    customer_id: uuid.UUID,
    customer_in: schemas.CustomerUpdate,
    db: Session = Depends(get_db)
) -> Any:
    customer = crud.customer_crud.get(db, id=customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return crud.customer_crud.update(db, db_obj=customer, obj_in=customer_in)

@router.post("/{customer_id}/loyalty", response_model=schemas.CustomerRead)
def update_loyalty(
    customer_id: uuid.UUID,
    points_change: float,
    reason: str,
    reference_id: uuid.UUID = None,
    db: Session = Depends(get_db)
) -> Any:
    try:
        return crud.customer_crud.update_loyalty(
            db, 
            customer_id=customer_id, 
            points_change=points_change, 
            reason=reason, 
            reference_id=reference_id
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
