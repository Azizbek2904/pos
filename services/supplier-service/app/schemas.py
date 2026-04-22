import uuid
from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime

class SupplierBase(BaseModel):
    name: str
    contact_person: Optional[str] = None
    phone: Optional[str] = None
    company_id: uuid.UUID

class SupplierCreate(SupplierBase):
    pass

class SupplierUpdate(BaseModel):
    name: Optional[str] = None
    contact_person: Optional[str] = None
    phone: Optional[str] = None

class SupplierRead(SupplierBase):
    id: uuid.UUID
    total_debt: float
    created_at: datetime

    class Config:
        from_attributes = True

class PurchaseInvoiceBase(BaseModel):
    supplier_id: uuid.UUID
    branch_id: uuid.UUID
    invoice_number: str
    total_amount: float
    paid_amount: float = 0.0
    status: str = "draft"
    company_id: uuid.UUID

class PurchaseInvoiceCreate(PurchaseInvoiceBase):
    pass

class PurchaseInvoiceRead(PurchaseInvoiceBase):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True
