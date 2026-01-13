"""
Settings endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.base import get_db
from app.models import Settings, User
from app.schemas import SettingsResponse, SettingsUpdate
from app.api.dependencies import get_current_user

router = APIRouter(prefix="/settings", tags=["Settings"])


@router.get("", response_model=List[SettingsResponse])
def get_all_settings(db: Session = Depends(get_db)):
    """
    Lấy tất cả cấu hình
    """
    settings = db.query(Settings).all()
    return settings


@router.get("/{key}", response_model=SettingsResponse)
def get_setting(
    key: str,
    db: Session = Depends(get_db)
):
    """
    Lấy cấu hình theo key
    """
    setting = db.query(Settings).filter(Settings.key == key).first()
    if not setting:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Setting '{key}' not found"
        )
    return setting


@router.put("/{key}", response_model=SettingsResponse)
def update_setting(
    key: str,
    setting_data: SettingsUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Cập nhật cấu hình (chỉ ADMIN)
    """
    # Check admin permission
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can update settings"
        )
    
    setting = db.query(Settings).filter(Settings.key == key).first()
    if not setting:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Setting '{key}' not found"
        )
    
    # Validate value for specific keys
    if key == "days_before_disbursement":
        try:
            days = int(setting_data.value)
            if days < 0 or days > 30:
                raise ValueError()
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="days_before_disbursement must be a number between 0 and 30"
            )
    
    setting.value = setting_data.value
    db.commit()
    db.refresh(setting)
    return setting

