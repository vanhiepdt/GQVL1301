"""
Settings schemas
"""

from pydantic import BaseModel
from datetime import datetime


class SettingsResponse(BaseModel):
    """Settings response schema"""
    id: int
    key: str
    value: str
    description: str | None
    updated_at: datetime
    
    class Config:
        from_attributes = True


class SettingsUpdate(BaseModel):
    """Settings update schema"""
    value: str

