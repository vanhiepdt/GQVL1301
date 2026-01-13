"""
Location models - Địa giới hành chính
"""

from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base


class Province(Base):
    """Province model - Tỉnh/Thành phố"""
    __tablename__ = "provinces"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(10), unique=True, nullable=False, index=True)
    name = Column(String(100), nullable=False)

    # Relationships
    branch_offices = relationship("BranchOffice", back_populates="province", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Province {self.name}>"


class Commune(Base):
    """Commune model - Xã/Phường"""
    __tablename__ = "communes"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(10), unique=True, nullable=False, index=True)
    name = Column(String(100), nullable=False)

    # Foreign key
    branch_office_id = Column(Integer, ForeignKey('branch_offices.id'), nullable=False)

    # Relationships
    branch_office = relationship("BranchOffice", back_populates="communes")
    villages = relationship("Village", back_populates="commune", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Commune {self.name}>"


class Village(Base):
    """Village model - Thôn/Bản (có ngày giải ngân cố định)"""
    __tablename__ = "villages"
    
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(10), unique=True, nullable=False, index=True)
    name = Column(String(100), nullable=False)
    
    # Ngày giải ngân cố định (1-31)
    disbursement_day = Column(Integer, nullable=False)  # 1-31
    
    # Foreign key
    commune_id = Column(Integer, ForeignKey('communes.id'), nullable=False)
    
    # Relationships
    commune = relationship("Commune", back_populates="villages")
    
    def __repr__(self):
        return f"<Village {self.name} (Day {self.disbursement_day})>"

