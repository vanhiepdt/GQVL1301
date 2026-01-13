"""
Contract models - Hợp đồng tín dụng
"""

from sqlalchemy import Column, Integer, String, Numeric, Date, DateTime, ForeignKey, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base


class ContractNumber(Base):
    """ContractNumber model - Quản lý số hợp đồng"""
    __tablename__ = "contract_numbers"
    
    id = Column(Integer, primary_key=True, index=True)
    year = Column(String(4), nullable=False, index=True)  # 2024, 2025, ...
    last_number = Column(Integer, nullable=False, default=0)  # 0, 1, 2, ...
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<ContractNumber {self.year}: {self.last_number}>"


class Contract(Base):
    """Contract model - Hợp đồng tín dụng"""
    __tablename__ = "contracts"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Contract number
    contract_number = Column(String(10), nullable=False)  # 001, 002, ...
    contract_year = Column(String(4), nullable=False)  # 2024, 2025
    full_contract_number = Column(String(50), unique=True, nullable=False, index=True)  # 001/2024/HĐ-TD
    
    # Google Docs
    google_doc_id = Column(String(100), nullable=False)
    google_doc_url = Column(Text, nullable=False)

    # Cloud Storage files
    pdf_path = Column(String(255), nullable=True)  # contracts/001-2024-HD-TD.pdf
    docx_path = Column(String(255), nullable=True)  # contracts/001-2024-HD-TD.docx
    pdf_url = Column(Text, nullable=True)  # https://storage.googleapis.com/...
    docx_url = Column(Text, nullable=True)  # https://storage.googleapis.com/...

    # Branch office info (stored as JSON)
    branch_office_info = Column(JSONB, nullable=False)
    # {
    #   "name": "Phòng Giao Dịch ABC",
    #   "address": "123 Street",
    #   "phone": "0123456789",
    #   "representative_name": "Nguyễn Văn A",
    #   "representative_position": "Giám đốc",
    #   "has_authorization": true,
    #   "authorization_number": "123/QĐ-ABC"
    # }

    # Borrower info (stored as JSON)
    borrower_info = Column(JSONB, nullable=False)
    # {
    #   "full_name": "Nguyễn Văn A",
    #   "id_card_number": "001234567890",
    #   "id_card_issue_date": "2020-01-01",
    #   "id_card_expiry_date": "2040-01-01",
    #   "id_card_issue_place": "Cục Cảnh sát...",
    #   "date_of_birth": "1990-01-01",
    #   "gender": "Nam",
    #   "phone": "0123456789",
    #   "current_address": "Thôn X, Xã Y, Tỉnh Z"
    # }
    
    # Location info (stored as JSON)
    location_info = Column(JSONB, nullable=False)
    # {
    #   "province_id": 1,
    #   "province_name": "Tỉnh ABC",
    #   "commune_id": 1,
    #   "commune_name": "Xã XYZ",
    #   "village_id": 1,
    #   "village_name": "Thôn 123",
    #   "disbursement_day": 15
    # }
    
    # Loan info (stored as JSON)
    loan_info = Column(JSONB, nullable=False)
    # {
    #   "amount": 50000000,
    #   "amount_in_words": "Năm mươi triệu đồng",
    #   "term_months": 24,
    #   "annual_interest_rate": 0.079248,
    #   "purpose": "Sản xuất nông nghiệp",
    #   "disbursement_date": "2024-01-15"
    # }
    
    # Calculated info (stored as JSON)
    calculated_info = Column(JSONB, nullable=False)
    # {
    #   "monthly_interest": 329270,
    #   "principal_repayment_schedule": [
    #     {"period": 1, "date": "2026-01-15", "amount": 50000000}
    #   ]
    # }
    
    # Foreign keys
    created_by = Column(Integer, ForeignKey('users.id'), nullable=False)
    branch_id = Column(Integer, ForeignKey('branches.id'), nullable=False)
    
    # Dates
    contract_date = Column(Date, nullable=True)  # Ngày hợp đồng
    transaction_date = Column(Date, nullable=True)  # Ngày giao dịch

    # Status
    status = Column(String(20), default='APPROVED')  # APPROVED, CANCELLED

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    created_by_user = relationship("User", back_populates="contracts")
    branch = relationship("Branch", back_populates="contracts")
    
    def __repr__(self):
        return f"<Contract {self.full_contract_number}>"

