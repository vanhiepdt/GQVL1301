"""
Schemas package
"""

from .auth import LoginRequest, TokenResponse, TokenData
from .user import UserCreate, UserUpdate, UserResponse, CurrentUser
from .contract import (
    BranchOfficeInfo,
    BorrowerInfo,
    LoanInfo,
    LocationInfo,
    ContractCreate,
    ContractResponse,
    ContractListItem,
    ContractListResponse
)
from .master_data import (
    ProvinceCreate,
    ProvinceUpdate,
    ProvinceResponse,
    CommuneCreate,
    CommuneUpdate,
    CommuneResponse,
    VillageCreate,
    VillageUpdate,
    VillageResponse,
    BranchResponse
)
from .branch_office import (
    Representative,
    BranchOfficeCreate,
    BranchOfficeUpdate,
    BranchOfficeResponse
)
from .settings import (
    SettingsResponse,
    SettingsUpdate
)

__all__ = [
    'LoginRequest',
    'TokenResponse',
    'TokenData',
    'UserCreate',
    'UserUpdate',
    'UserResponse',
    'CurrentUser',
    'BranchOfficeInfo',
    'BorrowerInfo',
    'LoanInfo',
    'LocationInfo',
    'ContractCreate',
    'ContractResponse',
    'ContractListItem',
    'ContractListResponse',
    'ProvinceCreate',
    'ProvinceUpdate',
    'ProvinceResponse',
    'CommuneCreate',
    'CommuneUpdate',
    'CommuneResponse',
    'VillageCreate',
    'VillageUpdate',
    'VillageResponse',
    'BranchResponse',
    'Representative',
    'BranchOfficeCreate',
    'BranchOfficeUpdate',
    'BranchOfficeResponse',
    'SettingsResponse',
    'SettingsUpdate'
]

