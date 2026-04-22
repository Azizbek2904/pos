import uuid
from enum import Enum
from datetime import datetime
from sqlalchemy import String, ForeignKey, Numeric, DateTime, Enum as SAEnum, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from common.models import Base, TimestampMixin, UUIDMixin, TenantMixin

class SaleStatus(str, Enum):
    COMPLETED = "completed"
    CANCELED = "canceled"
    REFUNDED = "refunded"

class PaymentMethod(str, Enum):
    CASH = "cash"
    CARD = "card"
    UZUM = "uzum"
    PAYME = "payme"
    CLICK = "click"
    DEBT = "debt"

class ShiftStatus(str, Enum):
    OPEN = "open"
    CLOSED = "closed"

class Register(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "registers"
    branch_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    name: Mapped[str] = mapped_column(String(100)) # e.g. "Kassa 1"
    is_active: Mapped[bool] = mapped_column(default=True)

class Shift(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "shifts"
    branch_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    register_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("registers.id"), index=True)
    cashier_id: Mapped[uuid.UUID] = mapped_column(index=True)
    
    opened_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    closed_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    
    initial_cash: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    final_cash: Mapped[float] = mapped_column(Numeric(12, 2), nullable=True)
    
    status: Mapped[ShiftStatus] = mapped_column(SAEnum(ShiftStatus), default=ShiftStatus.OPEN)

class Sale(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "sales"
    branch_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    register_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("registers.id"), index=True)
    cashier_id: Mapped[uuid.UUID] = mapped_column(index=True)
    shift_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("shifts.id"), index=True)
    
    receipt_number: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    total_amount: Mapped[float] = mapped_column(Numeric(12, 2))
    payable_amount: Mapped[float] = mapped_column(Numeric(12, 2))
    
    payment_method: Mapped[PaymentMethod] = mapped_column(SAEnum(PaymentMethod), default=PaymentMethod.CASH)
    status: Mapped[SaleStatus] = mapped_column(SAEnum(SaleStatus), default=SaleStatus.COMPLETED)

class SaleItem(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "sale_items"
    sale_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("sales.id"), index=True)
    product_id: Mapped[uuid.UUID] = mapped_column(index=True)
    quantity: Mapped[float] = mapped_column(Numeric(12, 2))
    unit_price: Mapped[float] = mapped_column(Numeric(12, 2))

class HeldSale(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "held_sales"
    branch_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    cashier_id: Mapped[uuid.UUID] = mapped_column(index=True)
    
    customer_name: Mapped[str] = mapped_column(String(100), nullable=True)
    cart_data: Mapped[dict] = mapped_column(JSON) # JSON snapshot of the cart
