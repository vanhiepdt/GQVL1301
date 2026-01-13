"""
Branch model - Phòng giao dịch
"""

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.base import Base


class Branch(Base):
    """Branch model - Phòng giao dịch"""
    __tablename__ = "branches"
    
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(20), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    address = Column(String(500), nullable=False)
    phone = Column(String(20), nullable=True)
    fax = Column(String(20), nullable=True)
    
    # Relationships
    users = relationship("User", back_populates="branch")
    contracts = relationship("Contract", back_populates="branch")
    
    def __repr__(self):
        return f"<Branch {self.name}>"

