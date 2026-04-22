import uuid
from enum import Enum
from sqlalchemy import String, Boolean, JSON, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.models import Base, TimestampMixin, UUIDMixin

class TenantStatus(str, Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"
    PENDING = "pending"

class Tenant(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "tenants"
    
    name: Mapped[str] = mapped_column(String(255), index=True)
    domain: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=True)
    
    owner_id: Mapped[uuid.UUID] = mapped_column(index=True) # ID from identity-service
    status: Mapped[TenantStatus] = mapped_column(default=TenantStatus.ACTIVE)
    
    config: Mapped[dict] = mapped_column(JSON, default=dict) # Branch limits, logo URL, etc.
    
    is_active: Mapped[bool] = mapped_column(default=True)
    
    branches: Mapped[list["Branch"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")

class Branch(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "branches"
    
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id"), index=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    address: Mapped[str] = mapped_column(String(500), nullable=True)
    phone: Mapped[str] = mapped_column(String(50), nullable=True)
    
    is_active: Mapped[bool] = mapped_column(default=True)
    config: Mapped[dict] = mapped_column(JSON, default=dict) # Branch-specific settings
    
    tenant: Mapped["Tenant"] = relationship(back_populates="branches")
