from typing import List, Optional
from sqlalchemy.orm import Session
import uuid
from . import models, schemas

class CRUDCustomer:
    def get(self, db: Session, id: uuid.UUID) -> Optional[models.Customer]:
        return db.query(models.Customer).filter(models.Customer.id == id).first()

    def get_multi(self, db: Session, company_id: uuid.UUID, skip: int = 0, limit: int = 100) -> List[models.Customer]:
        return db.query(models.Customer).filter(models.Customer.company_id == company_id).offset(skip).limit(limit).all()

    def create(self, db: Session, obj_in: schemas.CustomerCreate) -> models.Customer:
        db_obj = models.Customer(**obj_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, db_obj: models.Customer, obj_in: schemas.CustomerUpdate) -> models.Customer:
        update_data = obj_in.dict(exclude_unset=True)
        for field in update_data:
            setattr(db_obj, field, update_data[field])
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update_loyalty(self, db: Session, customer_id: uuid.UUID, points_change: float, reason: str, reference_id: Optional[uuid.UUID] = None) -> models.Customer:
        customer = self.get(db, id=customer_id)
        if not customer:
            raise ValueError("Customer not found")
        
        customer.loyalty_points += points_change
        if points_change > 0:
            customer.total_spent += points_change # Simplified assumption for loyalty reward logic
        
        log = models.LoyaltyLog(
            customer_id=customer_id,
            points_change=points_change,
            reason=reason,
            reference_id=reference_id,
            company_id=customer.company_id
        )
        db.add(log)
        db.commit()
        db.refresh(customer)
        return customer

customer_crud = CRUDCustomer()
