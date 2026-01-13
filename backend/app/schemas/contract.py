"""
Contract schemas
"""

from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional, List


class BorrowerInfo(BaseModel):
    """Borrower information schema"""
    full_name: str
    id_card_number: str
    id_card_type: str  # "Thẻ căn cước công dân" or "Thẻ căn cước"
    id_card_issue_date: date
    id_card_issue_place: str
    date_of_birth: date
    phone: str
    current_address: str
    residence_type: str  # "Thường trú" or "Tạm trú"


class LoanInfo(BaseModel):
    """Loan information schema"""
    amount: int  # Số tiền vay
    term_months: int  # Thời hạn (tháng)
    repayment_period_months: int  # Định kỳ hạn trả nợ gốc (tháng/kỳ)
    purpose: str  # Mục đích vay
    employees_created: int  # Số người tạo việc làm
    disbursement_date: date  # Ngày giải ngân
    final_repayment_date: date  # Hạn trả nợ cuối cùng


class BranchOfficeInfo(BaseModel):
    """Branch office information schema"""
    name: str  # Tên phòng giao dịch
    address: str  # Địa chỉ PGD
    phone: str  # Điện thoại PGD
    representative_name: str  # Người đại diện
    representative_position: str  # Chức vụ
    has_authorization: bool  # Có giấy ủy quyền không
    authorization_number: Optional[str] = None  # Số giấy ủy quyền (nếu có)


class LocationInfo(BaseModel):
    """Location information schema"""
    province_id: int
    commune_id: int
    village_id: int


class ContractCreate(BaseModel):
    """Contract creation schema"""
    branch_office_info: BranchOfficeInfo
    borrower_info: BorrowerInfo
    loan_info: LoanInfo
    location_info: LocationInfo
    contract_date: Optional[date] = None  # Ngày hợp đồng (mặc định là hôm nay)
    transaction_date: Optional[date] = None  # Ngày giao dịch


class ContractResponse(BaseModel):
    """Contract response schema"""
    id: int
    full_contract_number: str
    google_doc_id: str
    google_doc_url: str
    pdf_path: Optional[str] = None
    docx_path: Optional[str] = None
    pdf_url: Optional[str] = None  # Cloud Storage URL
    docx_url: Optional[str] = None  # Cloud Storage URL
    branch_office_info: dict
    borrower_info: dict
    loan_info: dict
    location_info: dict
    calculated_info: dict
    status: str
    contract_date: Optional[date] = None
    transaction_date: Optional[date] = None
    created_at: datetime
    created_by: int
    branch_id: int

    class Config:
        from_attributes = True


class ContractListItem(BaseModel):
    """Contract list item schema"""
    id: int
    full_contract_number: str
    borrower_name: str
    commune_name: Optional[str] = None
    village_name: Optional[str] = None
    loan_amount: int
    term_months: int
    disbursement_date: date
    status: str
    created_at: datetime
    google_doc_url: Optional[str] = None
    pdf_path: Optional[str] = None
    docx_path: Optional[str] = None
    pdf_url: Optional[str] = None  # Cloud Storage URL
    docx_url: Optional[str] = None  # Cloud Storage URL

    class Config:
        from_attributes = True


class ContractListResponse(BaseModel):
    """Paginated contract list response"""
    items: List[ContractListItem]
    total: int
    skip: int
    limit: int

