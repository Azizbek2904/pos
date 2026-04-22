from pydantic import BaseModel, ConfigDict
from typing import Optional, List
from datetime import datetime
import uuid
from .models import SubscriptionStatus, TransactionStatus

class PlanBase(BaseModel):
    name_uz: str
    name_ru: str
    price: float
    billing_cycle_days: int = 30
    max_branches: int = 1
    max_users: int = 5
    description_uz: Optional[str] = None
    description_ru: Optional[str] = None

class PlanRead(PlanBase):
    id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)

class CompanyBase(BaseModel):
    name: str
    subdomain: str
    owner_id: uuid.UUID

class CompanyCreate(CompanyBase):
    pass

class CompanyRead(CompanyBase):
    id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)

class SubscriptionRead(BaseModel):
    id: uuid.UUID
    plan_id: uuid.UUID
    status: SubscriptionStatus
    is_active: bool
    expires_at: datetime
    last_payment_at: Optional[datetime]
    days_remaining: int
    is_expiring_soon: bool
    model_config = ConfigDict(from_attributes=True)

class SubscribeRequest(BaseModel):
    plan_id: uuid.UUID
    provider: Optional[str] = None # click, payme

class PaymentInitiated(BaseModel):
    transaction_id: uuid.UUID
    payment_url: str

class WebhookPayload(BaseModel):
    event: str
    transaction_id: str
    amount: float
    net_amount: float
    status: str
