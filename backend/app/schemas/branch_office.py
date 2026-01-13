"""
Branch Office schemas
"""

from pydantic import BaseModel
from typing import Optional, List


class Representative(BaseModel):
    """Representative schema"""
    name: str
    position: str
    authorization_letter: Optional[str] = None
    is_default: bool = False


class BranchOfficeCreate(BaseModel):
    """Branch office creation schema"""
    code: str
    name: str
    address: str
    phone: str
    province_id: int
    representatives: List[Representative] = []


class BranchOfficeUpdate(BaseModel):
    """Branch office update schema"""
    code: Optional[str] = None
    name: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    province_id: Optional[int] = None
    representatives: Optional[List[Representative]] = None


class BranchOfficeResponse(BaseModel):
    """Branch office response schema"""
    id: int
    code: str
    name: str
    address: str
    phone: str
    province_id: int
    representatives: List[dict]

    class Config:
        from_attributes = True

