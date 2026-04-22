import uuid
from typing import Optional, Dict, Any
from pydantic import BaseModel
from datetime import datetime
from .models import TenantStatus

class TenantBase(BaseModel):
    name: str
    domain: Optional[str] = None
    owner_id: uuid.UUID
    config: Dict[str, Any] = {}

class TenantCreate(TenantBase):
    pass

class TenantUpdate(BaseModel):
    name: Optional[str] = None
    domain: Optional[str] = None
    status: Optional[TenantStatus] = None
    config: Optional[Dict[str, Any]] = None
    is_active: Optional[bool] = None

class TenantRead(TenantBase):
    id: uuid.UUID
    status: TenantStatus
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True
        use_enum_values = True
        
class BranchBase(BaseModel):
    name: str
    address: Optional[str] = None
    phone: Optional[str] = None
    is_active: bool = True
    config: Dict[str, Any] = {}

class BranchCreate(BranchBase):
    tenant_id: uuid.UUID

class BranchUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None
    config: Optional[Dict[str, Any]] = None

class BranchRead(BranchBase):
    id: uuid.UUID
    tenant_id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True
