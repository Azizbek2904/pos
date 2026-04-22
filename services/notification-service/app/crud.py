from typing import List, Optional
from sqlalchemy.orm import Session
import uuid
from . import models, schemas
from datetime import datetime

class CRUDNotification:
    def create(self, db: Session, obj_in: schemas.NotificationCreate) -> models.Notification:
        db_obj = models.Notification(**obj_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        
        # In a real system, here we would trigger an async task to send the notification
        self.send_mock(db, db_obj)
        
        return db_obj

    def send_mock(self, db: Session, notification: models.Notification):
        # Simulate sending
        notification.is_sent = True
        notification.sent_at = datetime.utcnow().isoformat()
        db.commit()
        db.refresh(notification)

    def get_multi(self, db: Session, company_id: uuid.UUID, skip: int = 0, limit: int = 100) -> List[models.Notification]:
        return db.query(models.Notification).filter(models.Notification.company_id == company_id).offset(skip).limit(limit).all()

notification_crud = CRUDNotification()
