from typing import Optional
from sqlalchemy.orm import Session
from . import models, schemas
from common.security import get_password_hash, verify_password

class CRUDUser:
    def get_by_username(self, db: Session, username: str) -> Optional[models.User]:
        return db.query(models.User).filter(models.User.username == username).first()

    def create(self, db: Session, obj_in: schemas.UserCreate) -> models.User:
        db_obj = models.User(
            username=obj_in.username,
            email=obj_in.email,
            hashed_password=get_password_hash(obj_in.password),
            full_name=obj_in.full_name,
            company_id=obj_in.company_id,
            branch_id=obj_in.branch_id,
            role_id=obj_in.role_id,
            is_active=True
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def authenticate(self, db: Session, username: str, password: str) -> Optional[models.User]:
        user = self.get_by_username(db, username)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user

user_crud = CRUDUser()
