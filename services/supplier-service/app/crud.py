from typing import List, Optional
from sqlalchemy.orm import Session
import uuid
from . import models, schemas

class CRUDSupplier:
    def get(self, db: Session, id: uuid.UUID) -> Optional[models.Supplier]:
        return db.query(models.Supplier).filter(models.Supplier.id == id).first()

    def get_multi(self, db: Session, company_id: uuid.UUID, skip: int = 0, limit: int = 100) -> List[models.Supplier]:
        return db.query(models.Supplier).filter(models.Supplier.company_id == company_id).offset(skip).limit(limit).all()

    def create(self, db: Session, obj_in: schemas.SupplierCreate) -> models.Supplier:
        db_obj = models.Supplier(**obj_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, db_obj: models.Supplier, obj_in: schemas.SupplierUpdate) -> models.Supplier:
        update_data = obj_in.dict(exclude_unset=True)
        for field in update_data:
            setattr(db_obj, field, update_data[field])
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def create_invoice(self, db: Session, obj_in: schemas.PurchaseInvoiceCreate) -> models.PurchaseInvoice:
        db_obj = models.PurchaseInvoice(**obj_in.dict())
        db.add(db_obj)
        
        # Update supplier debt if not fully paid
        supplier = self.get(db, id=obj_in.supplier_id)
        if supplier:
            supplier.total_debt += (obj_in.total_amount - obj_in.paid_amount)
            
        db.commit()
        db.refresh(db_obj)
        return db_obj

supplier_crud = CRUDSupplier()
