"""
Master data schemas
"""

from pydantic import BaseModel
from typing import Optional


class ProvinceCreate(BaseModel):
    """Province creation schema"""
    code: str
    name: str


class ProvinceUpdate(BaseModel):
    """Province update schema"""
    code: Optional[str] = None
    name: Optional[str] = None


class ProvinceResponse(BaseModel):
    """Province response schema"""
    id: int
    code: str
    name: str

    class Config:
        from_attributes = True


class CommuneCreate(BaseModel):
    """Commune creation schema"""
    code: str
    name: str
    branch_office_id: int


class CommuneUpdate(BaseModel):
    """Commune update schema"""
    code: Optional[str] = None
    name: Optional[str] = None
    branch_office_id: Optional[int] = None


class CommuneResponse(BaseModel):
    """Commune response schema"""
    id: int
    code: str
    name: str
    branch_office_id: int

    class Config:
        from_attributes = True


class VillageCreate(BaseModel):
    """Village creation schema"""
    code: str
    name: str
    commune_id: int
    disbursement_day: int


class VillageUpdate(BaseModel):
    """Village update schema"""
    code: Optional[str] = None
    name: Optional[str] = None
    commune_id: Optional[int] = None
    disbursement_day: Optional[int] = None


class VillageResponse(BaseModel):
    """Village response schema"""
    id: int
    code: str
    name: str
    commune_id: int
    disbursement_day: int

    class Config:
        from_attributes = True


class BranchResponse(BaseModel):
    """Branch response schema"""
    id: int
    code: str
    name: str
    address: str
    phone: Optional[str]
    fax: Optional[str]
    
    class Config:
        from_attributes = True

