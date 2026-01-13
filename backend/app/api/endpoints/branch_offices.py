"""
Branch Office endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.base import get_db
from app.models import User, BranchOffice
from app.schemas import BranchOfficeCreate, BranchOfficeResponse
from app.api.dependencies import get_current_user

router = APIRouter(prefix="/branch-offices", tags=["Branch Offices"])


@router.get("", response_model=List[BranchOfficeResponse])
def list_branch_offices(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Lấy danh sách branch offices đã nhập trước đó
    
    Args:
        db: Database session
        current_user: User hiện tại
        
    Returns:
        List of branch offices
    """
    # Get branch offices created by current user, ordered by most recent first
    branch_offices = db.query(BranchOffice).filter(
        BranchOffice.created_by == current_user.id
    ).order_by(BranchOffice.created_at.desc()).all()
    
    return branch_offices


@router.post("", response_model=BranchOfficeResponse, status_code=status.HTTP_201_CREATED)
def create_branch_office(
    branch_office_data: BranchOfficeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Lưu thông tin branch office mới
    
    Args:
        branch_office_data: Thông tin branch office
        db: Database session
        current_user: User hiện tại
        
    Returns:
        Branch office đã tạo
    """
    # Check if branch office with same name already exists for this user
    existing = db.query(BranchOffice).filter(
        BranchOffice.created_by == current_user.id,
        BranchOffice.name == branch_office_data.name
    ).first()
    
    if existing:
        # Update existing record instead of creating new one
        existing.address = branch_office_data.address
        existing.phone = branch_office_data.phone
        existing.representative_name = branch_office_data.representative_name
        existing.representative_position = branch_office_data.representative_position
        existing.has_authorization = branch_office_data.has_authorization
        existing.authorization_number = branch_office_data.authorization_number
        
        db.commit()
        db.refresh(existing)
        return existing
    
    # Create new branch office
    new_branch_office = BranchOffice(
        name=branch_office_data.name,
        address=branch_office_data.address,
        phone=branch_office_data.phone,
        representative_name=branch_office_data.representative_name,
        representative_position=branch_office_data.representative_position,
        has_authorization=branch_office_data.has_authorization,
        authorization_number=branch_office_data.authorization_number,
        created_by=current_user.id
    )
    
    db.add(new_branch_office)
    db.commit()
    db.refresh(new_branch_office)
    
    return new_branch_office


@router.get("/{branch_office_id}", response_model=BranchOfficeResponse)
def get_branch_office(
    branch_office_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Lấy thông tin branch office theo ID
    
    Args:
        branch_office_id: ID của branch office
        db: Database session
        current_user: User hiện tại
        
    Returns:
        Branch office info
    """
    branch_office = db.query(BranchOffice).filter(
        BranchOffice.id == branch_office_id,
        BranchOffice.created_by == current_user.id
    ).first()
    
    if not branch_office:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Branch office not found"
        )
    
    return branch_office

