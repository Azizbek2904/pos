from pydantic import BaseModel
from uuid import UUID
from typing import Optional

class CustomerRead(BaseModel):
    id: UUID
    full_name: str
    phone: Optional[str]
    total_spent: float

    class Config:
        from_attributes = True
