import uuid
from typing import Optional, List
from pydantic import BaseModel, EmailStr
from datetime import datetime

class CustomerBase(BaseModel):
    full_name: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    company_id: uuid.UUID

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None

class CustomerRead(CustomerBase):
    id: uuid.UUID
    loyalty_points: float
    total_spent: float
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class LoyaltyLogBase(BaseModel):
    customer_id: uuid.UUID
    points_change: float
    reason: str
    reference_id: Optional[uuid.UUID] = None
    company_id: uuid.UUID

class LoyaltyLogRead(LoyaltyLogBase):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True
