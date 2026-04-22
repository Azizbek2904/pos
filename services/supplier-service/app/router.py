from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid
from . import schemas, crud
from .db import get_db

router = APIRouter()

@router.post("/", response_model=schemas.SupplierRead)
def create_supplier(
    *,
    db: Session = Depends(get_db),
    supplier_in: schemas.SupplierCreate
) -> Any:
    return crud.supplier_crud.create(db, obj_in=supplier_in)

@router.get("/{supplier_id}", response_model=schemas.SupplierRead)
def get_supplier(
    supplier_id: uuid.UUID,
    db: Session = Depends(get_db)
) -> Any:
    supplier = crud.supplier_crud.get(db, id=supplier_id)
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return supplier

@router.get("/company/{company_id}", response_model=List[schemas.SupplierRead])
def get_suppliers(
    company_id: uuid.UUID,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
) -> Any:
    return crud.supplier_crud.get_multi(db, company_id=company_id, skip=skip, limit=limit)

@router.post("/invoices", response_model=schemas.PurchaseInvoiceRead)
def create_invoice(
    *,
    db: Session = Depends(get_db),
    invoice_in: schemas.PurchaseInvoiceCreate
) -> Any:
    return crud.supplier_crud.create_invoice(db, obj_in=invoice_in)
