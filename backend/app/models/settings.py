"""
Settings model - Cấu hình hệ thống
"""

from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.db.base import Base


class Settings(Base):
    """Settings model - Cấu hình hệ thống"""
    __tablename__ = "settings"
    
    id = Column(Integer, primary_key=True, index=True)
    key = Column(String(100), unique=True, nullable=False, index=True)
    value = Column(String(500), nullable=False)
    description = Column(String(500), nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Settings {self.key}={self.value}>"

