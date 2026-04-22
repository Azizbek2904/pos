import uuid
from sqlalchemy import String, ForeignKey, Numeric, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.models import Base, TimestampMixin, UUIDMixin, TenantMixin

class Customer(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "customers"
    full_name: Mapped[str] = mapped_column(String(255), index=True)
    phone: Mapped[str] = mapped_column(String(50), index=True, nullable=True)
    total_spent: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)

class Supplier(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "suppliers"
    name: Mapped[str] = mapped_column(String(255), index=True)
    phone: Mapped[str] = mapped_column(String(50), nullable=True)

class Purchase(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "purchases"
    supplier_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("suppliers.id"), index=True)
    branch_id: Mapped[uuid.UUID] = mapped_column(index=True)
    total_amount: Mapped[float] = mapped_column(Numeric(12, 2))
    status: Mapped[str] = mapped_column(String(50), default="RECEIVED")
