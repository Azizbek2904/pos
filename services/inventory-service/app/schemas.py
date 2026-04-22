from pydantic import BaseModel, ConfigDict
from typing import Optional, List
from datetime import datetime
import uuid
from .models import InventoryTransactionType

class StockBatchBase(BaseModel):
    product_id: uuid.UUID
    branch_id: uuid.UUID
    quantity: float
    cost_price: float
    production_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None
    batch_number: Optional[str] = None
    supplier_id: Optional[uuid.UUID] = None

class StockBatchRead(StockBatchBase):
    id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)

class StockUpdate(BaseModel):
    branch_id: uuid.UUID
    product_id: uuid.UUID
    quantity_change: float
    transaction_type: InventoryTransactionType
    reference_id: Optional[uuid.UUID] = None

class ExpiryAlert(BaseModel):
    product_id: uuid.UUID
    batch_id: uuid.UUID
    expiry_date: datetime
    days_until_expiry: int
    quantity: float
