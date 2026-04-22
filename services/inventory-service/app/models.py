import uuid
from enum import Enum
from datetime import datetime
from sqlalchemy import String, ForeignKey, Numeric, DateTime, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from common.models import Base, TimestampMixin, UUIDMixin, TenantMixin

class InventoryTransactionType(str, Enum):
    SALE = "sale"
    PURCHASE = "purchase"
    RETURN = "return"
    ADJUSTMENT = "adjustment"
    WASTE = "waste"

class StockBalance(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "stock_balances"
    branch_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    product_id: Mapped[uuid.UUID] = mapped_column(index=True)
    total_quantity: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)

class StockBatch(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "stock_batches"
    branch_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    product_id: Mapped[uuid.UUID] = mapped_column(index=True)
    
    quantity: Mapped[float] = mapped_column(Numeric(12, 2))
    cost_price: Mapped[float] = mapped_column(Numeric(12, 2))
    
    production_date: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    expiry_date: Mapped[datetime] = mapped_column(DateTime, nullable=True, index=True)
    
    supplier_id: Mapped[uuid.UUID] = mapped_column(nullable=True)
    batch_number: Mapped[str] = mapped_column(String(100), nullable=True)

class InventoryLedger(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "inventory_ledger"
    branch_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    product_id: Mapped[uuid.UUID] = mapped_column(index=True)
    batch_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("stock_batches.id"), nullable=True)
    
    quantity_change: Mapped[float] = mapped_column(Numeric(12, 2))
    transaction_type: Mapped[InventoryTransactionType] = mapped_column(SAEnum(InventoryTransactionType))
    reference_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=True)
