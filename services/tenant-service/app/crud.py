from typing import List, Optional
from sqlalchemy.orm import Session
import uuid
from . import models, schemas

class CRUDTenant:
    def get(self, db: Session, id: uuid.UUID) -> Optional[models.Tenant]:
        return db.query(models.Tenant).filter(models.Tenant.id == id).first()

    def get_by_owner(self, db: Session, owner_id: uuid.UUID) -> List[models.Tenant]:
        return db.query(models.Tenant).filter(models.Tenant.owner_id == owner_id).all()

    def get_by_domain(self, db: Session, domain: str) -> Optional[models.Tenant]:
        return db.query(models.Tenant).filter(models.Tenant.domain == domain).first()

    def create(self, db: Session, obj_in: schemas.TenantCreate) -> models.Tenant:
        db_obj = models.Tenant(**obj_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, db_obj: models.Tenant, obj_in: schemas.TenantUpdate) -> models.Tenant:
        update_data = obj_in.dict(exclude_unset=True)
        for field in update_data:
            setattr(db_obj, field, update_data[field])
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update_status(self, db: Session, db_obj: models.Tenant, status: models.TenantStatus) -> models.Tenant:
        db_obj.status = status
        db_obj.is_active = (status != models.TenantStatus.SUSPENDED)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_all(self, db: Session) -> List[models.Tenant]:
        return db.query(models.Tenant).all()

tenant_crud = CRUDTenant()

class CRUDBranch:
    def get(self, db: Session, id: uuid.UUID) -> Optional[models.Branch]:
        return db.query(models.Branch).filter(models.Branch.id == id).first()

    def get_by_tenant(self, db: Session, tenant_id: uuid.UUID) -> List[models.Branch]:
        return db.query(models.Branch).filter(models.Branch.tenant_id == tenant_id).all()

    def create(self, db: Session, obj_in: schemas.BranchCreate) -> models.Branch:
        db_obj = models.Branch(**obj_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, db_obj: models.Branch, obj_in: schemas.BranchUpdate) -> models.Branch:
        update_data = obj_in.dict(exclude_unset=True)
        for field in update_data:
            setattr(db_obj, field, update_data[field])
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete(self, db: Session, id: uuid.UUID) -> bool:
        db_obj = db.query(models.Branch).filter(models.Branch.id == id).first()
        if db_obj:
            db.delete(db_obj)
            db.commit()
            return True
        return False

branch_crud = CRUDBranch()
