import uuid
import enum
from sqlalchemy import String, ForeignKey, Numeric, Boolean, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.models import Base, TimestampMixin, UUIDMixin, TenantMixin

class UnitType(str, enum.Enum):
    PIECE = "piece"
    KG = "kg"
    GRAM = "gram"
    LITER = "liter"
    PACK = "pack"

class Product(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "products"
    
    name_uz: Mapped[str] = mapped_column(String(255), index=True)
    name_ru: Mapped[str] = mapped_column(String(255), index=True)
    
    barcode: Mapped[str] = mapped_column(String(100), index=True, nullable=True)
    sku: Mapped[str] = mapped_column(String(100), index=True, nullable=True)
    
    unit_type: Mapped[UnitType] = mapped_column(SAEnum(UnitType), default=UnitType.PIECE)
    
    category_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("categories.id"), nullable=True)
    cost_price: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    sale_price: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    
    track_inventory: Mapped[bool] = mapped_column(Boolean, default=True)
    expiry_tracking: Mapped[bool] = mapped_column(Boolean, default=False)
    
    low_stock_threshold: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)

class Category(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "categories"
    name_uz: Mapped[str] = mapped_column(String(100), index=True)
    name_ru: Mapped[str] = mapped_column(String(100), index=True)
    parent_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("categories.id"), nullable=True)
