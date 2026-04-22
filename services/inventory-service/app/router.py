from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid

from . import schemas, crud
from .db import get_db

router = APIRouter()

@router.post("/batch", response_model=schemas.StockBatchRead)
def create_batch(
    *,
    db: Session = Depends(get_db),
    batch_in: schemas.StockBatchBase
) -> Any:
    return crud.inventory_crud.create_batch(db, batch_in=batch_in)

@router.post("/update")
def update_inventory(
    *,
    db: Session = Depends(get_db),
    update_in: schemas.StockUpdate
) -> Any:
    """
    Handles stock deduction using FIFO (First-In, First-Out) across batches.
    """
    try:
        return crud.inventory_crud.update_stock(db, update_in=update_in)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/alerts/expiry", response_model=List[schemas.ExpiryAlert])
def get_expiry_alerts(
    branch_id: uuid.UUID,
    days: int = 30,
    db: Session = Depends(get_db)
):
    return crud.inventory_crud.get_expiry_alerts(db, branch_id=branch_id, days=days)

