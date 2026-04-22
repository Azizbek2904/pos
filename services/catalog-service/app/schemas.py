import uuid
from typing import Optional
from pydantic import BaseModel

class CategoryBase(BaseModel):
    name_uz: str
    name_ru: str
    description: Optional[str] = None
    parent_id: Optional[uuid.UUID] = None

class CategoryRead(CategoryBase):
    id: uuid.UUID
    
    class Config:
        from_attributes = True

class ProductBase(BaseModel):
    name_uz: str
    name_ru: str
    barcode: Optional[str] = None
    sku: Optional[str] = None
    category_id: Optional[uuid.UUID] = None
    cost_price: float = 0.0
    sale_price: float = 0.0
    track_inventory: bool = True
    low_stock_threshold: float = 0.0

class ProductRead(ProductBase):
    id: uuid.UUID
    
    class Config:
        from_attributes = True
