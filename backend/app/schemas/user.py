"""
User schemas
"""

from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class UserBase(BaseModel):
    """Base user schema"""
    username: str
    email: EmailStr
    full_name: str


class UserCreate(UserBase):
    """User creation schema"""
    password: str
    role_id: int
    branch_id: Optional[int] = None


class UserUpdate(BaseModel):
    """User update schema"""
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    role_id: Optional[int] = None
    branch_id: Optional[int] = None
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    """User response schema"""
    id: int
    role_id: int
    branch_id: Optional[int]
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class CurrentUser(UserResponse):
    """Current authenticated user schema"""
    role_name: str
    branch_name: Optional[str] = None

