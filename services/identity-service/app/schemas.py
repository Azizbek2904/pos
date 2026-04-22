from typing import Optional
from pydantic import BaseModel, EmailStr
from uuid import UUID

class Token(BaseModel):
    access_token: str
    token_type: str
    role: str
    company_id: Optional[UUID] = None
    branch_id: Optional[UUID] = None

class TokenPayload(BaseModel):
    sub: Optional[str] = None

class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: str
    is_active: bool = True
    company_id: Optional[UUID] = None
    branch_id: Optional[UUID] = None
    role_id: Optional[UUID] = None

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: UUID
    
    class Config:
        from_attributes = True
