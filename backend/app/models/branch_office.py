"""
Branch Office models - Master data cho phòng giao dịch
"""

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from app.db.base import Base


class BranchOffice(Base):
    """BranchOffice model - Phòng giao dịch (master data)"""
    __tablename__ = "branch_offices"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(10), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)  # Tên phòng giao dịch
    address = Column(String(500), nullable=False)  # Địa chỉ
    phone = Column(String(20), nullable=False)  # Điện thoại

    # Người đại diện (có thể có nhiều người)
    # [{"name": "Nguyễn Văn A", "position": "Giám đốc", "authorization_letter": "123/QĐ-ABC"}]
    representatives = Column(JSONB, nullable=False, default=[])

    # Foreign key
    province_id = Column(Integer, ForeignKey('provinces.id'), nullable=False)

    # Relationships
    province = relationship("Province", back_populates="branch_offices")
    communes = relationship("Commune", back_populates="branch_office", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<BranchOffice {self.name}>"

