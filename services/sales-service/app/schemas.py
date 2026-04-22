from pydantic import BaseModel, ConfigDict
from typing import Optional, List
from datetime import datetime
import uuid
from .models import SaleStatus, PaymentMethod, ShiftStatus

class RegisterBase(BaseModel):
    name: str
    branch_id: uuid.UUID
    is_active: bool = True

class RegisterCreate(RegisterBase):
    pass

class RegisterRead(RegisterBase):
    id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)

class SaleItemBase(BaseModel):
    product_id: uuid.UUID
    quantity: float
    unit_price: float

class SaleCreate(BaseModel):
    branch_id: uuid.UUID
    register_id: uuid.UUID
    items: List[SaleItemBase]
    discount_amount: float = 0.0
    payment_method: PaymentMethod = PaymentMethod.CASH
    shift_id: uuid.UUID

class SaleRead(BaseModel):
    id: uuid.UUID
    branch_id: uuid.UUID
    register_id: uuid.UUID
    cashier_id: uuid.UUID
    receipt_number: str
    total_amount: float
    payable_amount: float
    payment_method: PaymentMethod
    status: SaleStatus
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class ShiftCreate(BaseModel):
    branch_id: uuid.UUID
    register_id: uuid.UUID
    initial_cash: float = 0.0

class ShiftRead(BaseModel):
    id: uuid.UUID
    branch_id: uuid.UUID
    register_id: uuid.UUID
    cashier_id: uuid.UUID
    opened_at: datetime
    closed_at: Optional[datetime]
    initial_cash: float
    final_cash: Optional[float]
    status: ShiftStatus
    model_config = ConfigDict(from_attributes=True)

class HeldSaleCreate(BaseModel):
    branch_id: uuid.UUID
    customer_name: Optional[str] = None
    cart_data: dict

class HeldSaleRead(BaseModel):
    id: uuid.UUID
    customer_name: Optional[str] = None
    cart_data: dict
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
