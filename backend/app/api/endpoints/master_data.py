"""
Master data endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.base import get_db
from app.models import Province, Commune, Village, Branch, User, BranchOffice
from app.schemas import (
    ProvinceCreate,
    ProvinceUpdate,
    ProvinceResponse,
    BranchOfficeCreate,
    BranchOfficeUpdate,
    BranchOfficeResponse,
    CommuneCreate,
    CommuneUpdate,
    CommuneResponse,
    VillageCreate,
    VillageUpdate,
    VillageResponse,
    BranchResponse
)
from app.api.dependencies import get_current_user
from app.services import DateService
from pydantic import BaseModel
from datetime import date as date_type

router = APIRouter(prefix="/master-data", tags=["Master Data"])


class DefaultDatesResponse(BaseModel):
    """Default dates response"""
    disbursement_date: date_type
    contract_date: date_type


@router.get("/provinces", response_model=List[ProvinceResponse])
def get_provinces(db: Session = Depends(get_db)):
    """
    Lấy danh sách tỉnh/thành phố

    Args:
        db: Database session

    Returns:
        Danh sách tỉnh
    """
    provinces = db.query(Province).order_by(Province.name).all()
    return provinces


@router.post("/provinces", response_model=ProvinceResponse, status_code=status.HTTP_201_CREATED)
def create_province(
    province_data: ProvinceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Tạo tỉnh/thành phố mới (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can create province"
        )

    # Check duplicate code
    existing = db.query(Province).filter(Province.code == province_data.code).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Province code already exists"
        )

    province = Province(**province_data.dict())
    db.add(province)
    db.commit()
    db.refresh(province)
    return province


@router.put("/provinces/{province_id}", response_model=ProvinceResponse)
def update_province(
    province_id: int,
    province_data: ProvinceUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Cập nhật tỉnh/thành phố (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can update province"
        )

    province = db.query(Province).filter(Province.id == province_id).first()
    if not province:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Province not found"
        )

    # Check duplicate code if updating
    if province_data.code and province_data.code != province.code:
        existing = db.query(Province).filter(Province.code == province_data.code).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Province code already exists"
            )

    # Update fields
    for field, value in province_data.dict(exclude_unset=True).items():
        setattr(province, field, value)

    db.commit()
    db.refresh(province)
    return province


@router.delete("/provinces/{province_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_province(
    province_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Xóa tỉnh/thành phố (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can delete province"
        )

    province = db.query(Province).filter(Province.id == province_id).first()
    if not province:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Province not found"
        )

    db.delete(province)
    db.commit()
    return None


# ==================== BRANCH OFFICE ENDPOINTS ====================

@router.get("/branch-offices/{province_id}", response_model=List[BranchOfficeResponse])
def get_branch_offices(
    province_id: int,
    db: Session = Depends(get_db)
):
    """
    Lấy danh sách phòng giao dịch theo tỉnh

    Args:
        province_id: ID của tỉnh
        db: Database session

    Returns:
        Danh sách phòng giao dịch
    """
    branch_offices = db.query(BranchOffice).filter(
        BranchOffice.province_id == province_id
    ).order_by(BranchOffice.name).all()
    return branch_offices


@router.get("/branch-office/{branch_office_id}", response_model=BranchOfficeResponse)
def get_branch_office_by_id(
    branch_office_id: int,
    db: Session = Depends(get_db)
):
    """
    Lấy thông tin phòng giao dịch theo ID

    Args:
        branch_office_id: ID của phòng giao dịch
        db: Database session

    Returns:
        Thông tin phòng giao dịch
    """
    branch_office = db.query(BranchOffice).filter(BranchOffice.id == branch_office_id).first()
    if not branch_office:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Branch office not found"
        )
    return branch_office


@router.post("/branch-offices", response_model=BranchOfficeResponse, status_code=status.HTTP_201_CREATED)
def create_branch_office(
    branch_office_data: BranchOfficeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Tạo phòng giao dịch mới (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can create branch office"
        )

    # Check duplicate code
    existing = db.query(BranchOffice).filter(BranchOffice.code == branch_office_data.code).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Branch office code already exists"
        )

    # Convert representatives to dict
    data = branch_office_data.dict()
    data['representatives'] = [rep.dict() for rep in branch_office_data.representatives]

    branch_office = BranchOffice(**data)
    db.add(branch_office)
    db.commit()
    db.refresh(branch_office)
    return branch_office


@router.put("/branch-offices/{branch_office_id}", response_model=BranchOfficeResponse)
def update_branch_office(
    branch_office_id: int,
    branch_office_data: BranchOfficeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Cập nhật phòng giao dịch (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can update branch office"
        )

    branch_office = db.query(BranchOffice).filter(BranchOffice.id == branch_office_id).first()
    if not branch_office:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Branch office not found"
        )

    # Check duplicate code if updating
    if branch_office_data.code and branch_office_data.code != branch_office.code:
        existing = db.query(BranchOffice).filter(BranchOffice.code == branch_office_data.code).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Branch office code already exists"
            )

    # Update fields
    data = branch_office_data.dict(exclude_unset=True)
    if 'representatives' in data and data['representatives'] is not None:
        data['representatives'] = [rep.dict() for rep in branch_office_data.representatives]

    for field, value in data.items():
        setattr(branch_office, field, value)

    db.commit()
    db.refresh(branch_office)
    return branch_office


@router.delete("/branch-offices/{branch_office_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_branch_office(
    branch_office_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Xóa phòng giao dịch (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can delete branch office"
        )

    branch_office = db.query(BranchOffice).filter(BranchOffice.id == branch_office_id).first()
    if not branch_office:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Branch office not found"
        )

    db.delete(branch_office)
    db.commit()
    return None


# ==================== COMMUNE ENDPOINTS ====================

@router.get("/communes/{branch_office_id}", response_model=List[CommuneResponse])
def get_communes(
    branch_office_id: int,
    db: Session = Depends(get_db)
):
    """
    Lấy danh sách xã/phường theo phòng giao dịch

    Args:
        branch_office_id: ID của phòng giao dịch
        db: Database session

    Returns:
        Danh sách xã/phường
    """
    communes = db.query(Commune).filter(
        Commune.branch_office_id == branch_office_id
    ).order_by(Commune.name).all()
    return communes


@router.post("/communes", response_model=CommuneResponse, status_code=status.HTTP_201_CREATED)
def create_commune(
    commune_data: CommuneCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Tạo xã/phường mới (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can create commune"
        )

    # Check duplicate code
    existing = db.query(Commune).filter(Commune.code == commune_data.code).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Commune code already exists"
        )

    commune = Commune(**commune_data.dict())
    db.add(commune)
    db.commit()
    db.refresh(commune)
    return commune


@router.put("/communes/{commune_id}", response_model=CommuneResponse)
def update_commune(
    commune_id: int,
    commune_data: CommuneUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Cập nhật xã/phường (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can update commune"
        )

    commune = db.query(Commune).filter(Commune.id == commune_id).first()
    if not commune:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Commune not found"
        )

    # Check duplicate code if updating
    if commune_data.code and commune_data.code != commune.code:
        existing = db.query(Commune).filter(Commune.code == commune_data.code).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Commune code already exists"
            )

    # Update fields
    for field, value in commune_data.dict(exclude_unset=True).items():
        setattr(commune, field, value)

    db.commit()
    db.refresh(commune)
    return commune


@router.delete("/communes/{commune_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_commune(
    commune_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Xóa xã/phường (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can delete commune"
        )

    commune = db.query(Commune).filter(Commune.id == commune_id).first()
    if not commune:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Commune not found"
        )

    db.delete(commune)
    db.commit()
    return None


@router.get("/villages/{commune_id}", response_model=List[VillageResponse])
def get_villages(
    commune_id: int,
    db: Session = Depends(get_db)
):
    """
    Lấy danh sách thôn/bản theo xã

    Args:
        commune_id: ID của xã
        db: Database session

    Returns:
        Danh sách thôn/bản
    """
    villages = db.query(Village).filter(
        Village.commune_id == commune_id
    ).order_by(Village.name).all()
    return villages


@router.post("/villages", response_model=VillageResponse, status_code=status.HTTP_201_CREATED)
def create_village(
    village_data: VillageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Tạo thôn/bản mới (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can create village"
        )

    # Validate disbursement_day (1-31)
    if village_data.disbursement_day < 1 or village_data.disbursement_day > 31:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Disbursement day must be between 1 and 31"
        )

    # Check duplicate code
    existing = db.query(Village).filter(Village.code == village_data.code).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Village code already exists"
        )

    village = Village(**village_data.dict())
    db.add(village)
    db.commit()
    db.refresh(village)
    return village


@router.put("/villages/{village_id}", response_model=VillageResponse)
def update_village(
    village_id: int,
    village_data: VillageUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Cập nhật thôn/bản (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can update village"
        )

    village = db.query(Village).filter(Village.id == village_id).first()
    if not village:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Village not found"
        )

    # Validate disbursement_day if updating
    if village_data.disbursement_day is not None:
        if village_data.disbursement_day < 1 or village_data.disbursement_day > 31:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Disbursement day must be between 1 and 31"
            )

    # Check duplicate code if updating
    if village_data.code and village_data.code != village.code:
        existing = db.query(Village).filter(Village.code == village_data.code).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Village code already exists"
            )

    # Update fields
    for field, value in village_data.dict(exclude_unset=True).items():
        setattr(village, field, value)

    db.commit()
    db.refresh(village)
    return village


@router.delete("/villages/{village_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_village(
    village_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Xóa thôn/bản (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can delete village"
        )

    village = db.query(Village).filter(Village.id == village_id).first()
    if not village:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Village not found"
        )

    db.delete(village)
    db.commit()
    return None


@router.get("/default-dates/{village_id}", response_model=DefaultDatesResponse)
def get_default_dates(
    village_id: int,
    db: Session = Depends(get_db)
):
    """
    Tính ngày giải ngân và ngày hợp đồng mặc định dựa trên thôn/bản

    Args:
        village_id: ID của thôn/bản
        db: Database session

    Returns:
        Ngày giải ngân và ngày hợp đồng mặc định
    """
    # Check if village exists
    village = db.query(Village).filter(Village.id == village_id).first()
    if not village:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Village not found"
        )

    dates = DateService.calculate_default_dates(village_id, db)
    return dates


@router.get("/branches", response_model=List[BranchResponse])
def get_branches(db: Session = Depends(get_db)):
    """
    Lấy danh sách phòng giao dịch

    Args:
        db: Database session

    Returns:
        Danh sách phòng giao dịch
    """
    branches = db.query(Branch).order_by(Branch.name).all()
    return branches

