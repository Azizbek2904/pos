import uuid
from typing import Optional, Dict, Any
from pydantic import BaseModel
from datetime import datetime

class NotificationBase(BaseModel):
    recipient: str
    type: str # email, sms, push
    title: Optional[str] = None
    message: str
    company_id: uuid.UUID
    meta: Dict[str, Any] = {}

class NotificationCreate(NotificationBase):
    pass

class NotificationRead(NotificationBase):
    id: uuid.UUID
    is_sent: bool
    sent_at: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
