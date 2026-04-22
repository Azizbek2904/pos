from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid

from . import schemas, crud
from .db import get_db

router = APIRouter()

# --- SHIFT MANAGEMENT ---

@router.post("/shifts/open", response_model=schemas.ShiftRead)
def open_shift(
    *,
    db: Session = Depends(get_db),
    cashier_id: uuid.UUID,
    shift_in: schemas.ShiftCreate
) -> Any:
    # Check if cashier already has an open shift
    active_shift = crud.sales_crud.get_active_shift(db, cashier_id=cashier_id)
    if active_shift:
        raise HTTPException(status_code=400, detail="Cashier already has an open shift")
    
    return crud.sales_crud.open_shift(db, cashier_id=cashier_id, shift_in=shift_in)

@router.post("/shifts/close/{shift_id}", response_model=schemas.ShiftRead)
def close_shift(
    shift_id: uuid.UUID,
    final_cash: float,
    db: Session = Depends(get_db)
) -> Any:
    shift = crud.sales_crud.close_shift(db, shift_id=shift_id, final_cash=final_cash)
    if not shift:
        raise HTTPException(status_code=404, detail="Open shift not found")
    return shift

# --- HELD SALES (PARKING) ---

@router.post("/held-sales", response_model=schemas.HeldSaleRead)
def hold_sale(
    *,
    db: Session = Depends(get_db),
    cashier_id: uuid.UUID,
    held_in: schemas.HeldSaleCreate
) -> Any:
    return crud.sales_crud.hold_sale(db, cashier_id=cashier_id, held_in=held_in)

@router.get("/held-sales", response_model=List[schemas.HeldSaleRead])
def get_held_sales(
    cashier_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    return crud.sales_crud.get_held_sales(db, cashier_id=cashier_id)

# --- CHECKOUT ---

@router.post("/checkout", response_model=schemas.SaleRead)
async def create_sale(
    *,
    db: Session = Depends(get_db),
    company_id: uuid.UUID,
    cashier_id: uuid.UUID,
    sale_in: schemas.SaleCreate
) -> Any:
    try:
        return await crud.sales_crud.create_sale(
            db, 
            company_id=company_id, 
            cashier_id=cashier_id, 
            sale_in=sale_in
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Checkout failed: {str(e)}")

@router.get("/receipt/{sale_id}")
def get_receipt_data(
    sale_id: uuid.UUID,
    db: Session = Depends(get_db)
) -> Any:
    """
    Returns data formatted for thermal printers (Monoblock/ESC-POS).
    """
    receipt = crud.sales_crud.get_sale_receipt(db, sale_id=sale_id)
    if not receipt:
        raise HTTPException(status_code=404, detail="Sale not found")
    return receipt

# --- REGISTER (KASSA) MANAGEMENT ---

@router.post("/registers", response_model=schemas.RegisterRead)
def create_register(
    *,
    db: Session = Depends(get_db),
    company_id: uuid.UUID,
    register_in: schemas.RegisterCreate
) -> Any:
    return crud.register_crud.create(db, company_id=company_id, obj_in=register_in)

@router.get("/registers/branch/{branch_id}", response_model=List[schemas.RegisterRead])
def list_branch_registers(
    branch_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    return crud.register_crud.get_by_branch(db, branch_id=branch_id)

@router.delete("/registers/{register_id}")
def delete_register(
    register_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    success = crud.register_crud.delete(db, id=register_id)
    if not success:
        raise HTTPException(status_code=404, detail="Register not found")
    return {"status": "success"}
