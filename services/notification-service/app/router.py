from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid
from . import schemas, crud
from .db import get_db

router = APIRouter()

@router.post("/", response_model=schemas.NotificationRead)
def send_notification(
    *,
    db: Session = Depends(get_db),
    notification_in: schemas.NotificationCreate
) -> Any:
    return crud.notification_crud.create(db, obj_in=notification_in)

@router.get("/company/{company_id}", response_model=List[schemas.NotificationRead])
def get_notifications(
    company_id: uuid.UUID,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
) -> Any:
    return crud.notification_crud.get_multi(db, company_id=company_id, skip=skip, limit=limit)
