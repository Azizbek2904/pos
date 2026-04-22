import uuid
from sqlalchemy import String, Numeric, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from common.models import Base, UUIDMixin, TimestampMixin, TenantMixin

class Supplier(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "suppliers"
    
    name: Mapped[str] = mapped_column(String(255), index=True)
    contact_person: Mapped[str] = mapped_column(String(255), nullable=True)
    phone: Mapped[str] = mapped_column(String(50), nullable=True)
    
    total_debt: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)

class PurchaseInvoice(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "purchase_invoices"
    supplier_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("suppliers.id"))
    branch_id: Mapped[uuid.UUID] = mapped_column(index=True)
    
    invoice_number: Mapped[str] = mapped_column(String(100), index=True)
    total_amount: Mapped[float] = mapped_column(Numeric(12, 2))
    paid_amount: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    
    status: Mapped[str] = mapped_column(String(20), default="draft") # draft, received, partial, paid
