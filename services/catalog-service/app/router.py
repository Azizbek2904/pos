from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas
from .db import get_db
import uuid

router = APIRouter()

@router.get("/barcode/{barcode}", response_model=schemas.ProductRead)
def get_product_by_barcode(
    barcode: str,
    company_id: uuid.UUID, # This would normally come from a shared Auth Middleware
    db: Session = Depends(get_db)
) -> Any:
    """
    HARDWARE SCANNER FLOW: Fast lookup by barcode.
    Optimized with indexes in the DB.
    """
    product = db.query(models.Product).filter(
        models.Product.company_id == company_id,
        models.Product.barcode == barcode
    ).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("/{product_id}", response_model=schemas.ProductRead)
def get_product(product_id: uuid.UUID, company_id: uuid.UUID, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(
        models.Product.id == product_id,
        models.Product.company_id == company_id
    ).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
