import uuid
from sqlalchemy import String, Numeric, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from common.models import Base, UUIDMixin, TimestampMixin, TenantMixin

class Customer(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "customers"
    
    full_name: Mapped[str] = mapped_column(String(255), index=True)
    phone: Mapped[str] = mapped_column(String(50), index=True, nullable=True)
    email: Mapped[str] = mapped_column(String(255), nullable=True)
    
    loyalty_points: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    is_active: Mapped[bool] = mapped_column(default=True)
    
    # Advanced CRM fields
    total_spent: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    last_purchase_at: Mapped[str] = mapped_column(String(50), nullable=True) # ISO Date

class LoyaltyLog(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "loyalty_logs"
    customer_id: Mapped[uuid.UUID] = mapped_column(index=True)
    points_change: Mapped[float] = mapped_column(Numeric(12, 2))
    reason: Mapped[str] = mapped_column(String(255)) # purchase, refund, manual_adjustment
    reference_id: Mapped[uuid.UUID] = mapped_column(index=True, nullable=True)
