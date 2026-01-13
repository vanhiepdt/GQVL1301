"""
Contract endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import Integer, cast
from typing import List, Optional
from datetime import datetime, date
from app.db.base import get_db
from app.models import User, Contract, ContractNumber, Province, Commune, Village
from app.schemas import ContractCreate, ContractResponse, ContractListItem, ContractListResponse
from app.api.dependencies import get_current_user
from app.services import CalculationService, NumberService, GoogleDocsService, LoanService
from app.core.config import settings
from app.core.constants import CONTRACT_NUMBER_FORMAT, ContractStatus

router = APIRouter(prefix="/contracts", tags=["Contracts"])


@router.post("", response_model=ContractResponse, status_code=status.HTTP_201_CREATED)
def create_contract(
    contract_data: ContractCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Tạo hợp đồng mới
    
    Args:
        contract_data: Thông tin hợp đồng
        db: Database session
        current_user: User hiện tại
        
    Returns:
        Contract đã tạo
    """
    # Validate loan amount and term
    if contract_data.loan_info.amount > settings.MAX_LOAN_AMOUNT:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Loan amount exceeds maximum: {settings.MAX_LOAN_AMOUNT:,} VNĐ"
        )
    
    if contract_data.loan_info.term_months > settings.MAX_LOAN_TERM_MONTHS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Loan term exceeds maximum: {settings.MAX_LOAN_TERM_MONTHS} months"
        )

    print("=== CREATE CONTRACT DEBUG ===")
    print(f"contract_date type: {type(contract_data.contract_date)}, value: {contract_data.contract_date}")
    print(f"transaction_date type: {type(contract_data.transaction_date)}, value: {contract_data.transaction_date}")

    # Get location info
    province = db.query(Province).filter(Province.id == contract_data.location_info.province_id).first()
    commune = db.query(Commune).filter(Commune.id == contract_data.location_info.commune_id).first()
    village = db.query(Village).filter(Village.id == contract_data.location_info.village_id).first()
    
    if not province or not commune or not village:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid location information"
        )
    
    # Generate contract number
    current_year = str(datetime.now().year)
    contract_number_record = db.query(ContractNumber).filter(
        ContractNumber.year == current_year
    ).first()
    
    if not contract_number_record:
        contract_number_record = ContractNumber(year=current_year, last_number=0)
        db.add(contract_number_record)
        db.flush()
    
    # Increment number
    contract_number_record.last_number += 1
    new_number = contract_number_record.last_number
    db.commit()
    
    # Format contract number
    contract_number = f"{new_number:03d}"
    full_contract_number = CONTRACT_NUMBER_FORMAT.format(number=new_number, year=current_year)
    
    # Calculate ID card expiry using LoanService
    loan_service = LoanService()
    id_card_expiry = loan_service.calculate_id_card_expiry(
        contract_data.borrower_info.date_of_birth,
        contract_data.borrower_info.id_card_issue_date
    )

    # Calculate repayment schedule using LoanService
    repayment_schedule = loan_service.calculate_repayment_schedule(
        contract_data.loan_info.amount,
        contract_data.loan_info.disbursement_date,
        contract_data.loan_info.term_months,
        contract_data.loan_info.repayment_period_months
    )

    # Also use CalculationService for other calculations
    calc_service = CalculationService()

    # Calculate monthly interest
    monthly_interest = calc_service.calculate_monthly_interest(
        contract_data.loan_info.amount,
        settings.ANNUAL_INTEREST_RATE
    )
    
    # Convert amount to text
    amount_in_words = loan_service.number_to_vietnamese_words(contract_data.loan_info.amount)

    # Format repayment schedule
    repayment_schedule_text = loan_service.format_repayment_schedule(repayment_schedule)

    # Format date of birth
    date_of_birth_str = contract_data.borrower_info.date_of_birth.strftime("%d/%m/%Y")

    # Format final repayment date
    final_repayment_date_str = contract_data.loan_info.final_repayment_date.strftime("%d/%m/%Y")

    # Format authorization info
    authorization_text = ""
    if contract_data.branch_office_info.has_authorization and contract_data.branch_office_info.authorization_number:
        authorization_text = contract_data.branch_office_info.authorization_number
    else:
        authorization_text = "Không có"

    # Use contract_date if provided, otherwise use today
    contract_date = contract_data.contract_date if contract_data.contract_date else datetime.now().date()

    # Prepare data for Google Docs
    try:
        google_service = GoogleDocsService()

        # Prepare replacements for template
        replacements = {
            # Branch office info
            "{{phonggiaodich}}": contract_data.branch_office_info.name,
            "{{diachiphonggiaodich}}": contract_data.branch_office_info.address,
            "{{dienthoaiphonggiaodich}}": contract_data.branch_office_info.phone,
            "{{daidienphonggiaodich}}": contract_data.branch_office_info.representative_name,
            "{{chuvudaidienphonggiaodich}}": contract_data.branch_office_info.representative_position,
            "{{giayuyquyenphonggiaodich}}": authorization_text,

            # Contract info
            "{{sohopdong}}": str(contract_number),
            "{{namhopdong}}": str(current_year),
            "{{ngayhopdong}}": contract_date.strftime("%d"),
            "{{thanghopdong}}": contract_date.strftime("%m"),
            "{{namhopdong2}}": contract_date.strftime("%Y"),

            # Borrower info
            "{{hovatennguoivay}}": contract_data.borrower_info.full_name,
            "{{hovaten}}": contract_data.borrower_info.full_name,  # Keep old placeholder for compatibility
            "{{ngaythangnamsinhnguoivay}}": date_of_birth_str,
            "{{ngaysinh}}": date_of_birth_str,  # Keep old placeholder
            "{{thecancuoccongdan/thecancuoc}}": contract_data.borrower_info.id_card_type,
            "{{sothecancuoccongdan}}": contract_data.borrower_info.id_card_number,
            "{{cmnd}}": contract_data.borrower_info.id_card_number,  # Keep old placeholder
            "{{ngaycapthecancuoc}}": contract_data.borrower_info.id_card_issue_date.strftime("%d/%m/%Y"),
            "{{ngaycap}}": contract_data.borrower_info.id_card_issue_date.strftime("%d/%m/%Y"),  # Keep old placeholder
            "{{noicapthecancuoc}}": contract_data.borrower_info.id_card_issue_place,
            "{{noicap}}": contract_data.borrower_info.id_card_issue_place,  # Keep old placeholder
            "{{thoihanthecancuoc}}": id_card_expiry.strftime("%d/%m/%Y") if isinstance(id_card_expiry, date) else id_card_expiry,
            "{{dienthoailienhe}}": contract_data.borrower_info.phone,
            "{{dienthoai}}": contract_data.borrower_info.phone,  # Keep old placeholder
            "{{noiohienay}}": contract_data.borrower_info.current_address,
            "{{diachi}}": contract_data.borrower_info.current_address,  # Keep old placeholder
            "{{thuongtru/tamtru}}": contract_data.borrower_info.residence_type,

            # Location info
            "{{tinh}}": province.name,
            "{{xa}}": commune.name,
            "{{thon}}": village.name,

            # Loan info
            "{{sotienvaybangso}}": f"{contract_data.loan_info.amount:,}",
            "{{sotien}}": f"{contract_data.loan_info.amount:,}",  # Keep old placeholder
            "{{sotienvaybangchu}}": amount_in_words,
            "{{sotienbangchu}}": amount_in_words,  # Keep old placeholder
            "{{thoihanchovaythang}}": str(contract_data.loan_info.term_months),
            "{{kyhan}}": str(contract_data.loan_info.term_months),  # Keep old placeholder
            "{{mucdichsudungtienvay}}": contract_data.loan_info.purpose,
            "{{mucdich}}": contract_data.loan_info.purpose,  # Keep old placeholder
            "{{songuoitaovieclam}}": str(contract_data.loan_info.employees_created),
            "{{laisuat}}": f"{settings.ANNUAL_INTEREST_RATE * 100:.4f}",
            "{{ngaygiaingan}}": contract_data.loan_info.disbursement_date.strftime("%d/%m/%Y"),
            "{{thoihantrano}}": final_repayment_date_str,
            "{{laihangthang}}": f"{monthly_interest:,.0f}",
            "{{ngaytrakygoc/sotientrakygoc}}": repayment_schedule_text,
        }

        # Create Google Docs document and upload to Cloud Storage
        doc_result = google_service.create_contract_document(
            title=f"Hợp đồng {full_contract_number}",
            replacements=replacements,
            contract_number=full_contract_number,
            share_with_email=None  # Can add user email here if needed
        )

        google_doc_id = doc_result["document_id"]
        google_doc_url = doc_result["document_url"]
        pdf_path = doc_result.get("pdf_path", "")
        docx_path = doc_result.get("docx_path", "")
        pdf_url = doc_result.get("pdf_url", "")
        docx_url = doc_result.get("docx_url", "")

    except Exception as e:
        # If Google Docs fails, use placeholder
        print(f"Google Docs error: {e}")
        google_doc_id = "error"
        google_doc_url = f"Error: {str(e)}"
        pdf_path = ""
        docx_path = ""
        pdf_url = ""
        docx_url = ""
    
    # Create contract record
    new_contract = Contract(
        contract_number=contract_number,
        contract_year=current_year,
        full_contract_number=full_contract_number,
        google_doc_id=google_doc_id,
        google_doc_url=google_doc_url,
        pdf_path=pdf_path,
        docx_path=docx_path,
        pdf_url=pdf_url,
        docx_url=docx_url,
        contract_date=contract_date,
        transaction_date=contract_data.transaction_date,
        branch_office_info={
            "name": contract_data.branch_office_info.name,
            "address": contract_data.branch_office_info.address,
            "phone": contract_data.branch_office_info.phone,
            "representative_name": contract_data.branch_office_info.representative_name,
            "representative_position": contract_data.branch_office_info.representative_position,
            "has_authorization": contract_data.branch_office_info.has_authorization,
            "authorization_number": contract_data.branch_office_info.authorization_number
        },
        borrower_info={
            "full_name": contract_data.borrower_info.full_name,
            "id_card_number": contract_data.borrower_info.id_card_number,
            "id_card_type": contract_data.borrower_info.id_card_type,
            "id_card_issue_date": contract_data.borrower_info.id_card_issue_date.isoformat(),
            "id_card_expiry_date": id_card_expiry.isoformat() if isinstance(id_card_expiry, date) else id_card_expiry,
            "id_card_issue_place": contract_data.borrower_info.id_card_issue_place,
            "date_of_birth": contract_data.borrower_info.date_of_birth.isoformat(),
            "phone": contract_data.borrower_info.phone,
            "current_address": contract_data.borrower_info.current_address,
            "residence_type": contract_data.borrower_info.residence_type
        },
        location_info={
            "province_id": province.id,
            "province_name": province.name,
            "commune_id": commune.id,
            "commune_name": commune.name,
            "village_id": village.id,
            "village_name": village.name,
            "disbursement_day": village.disbursement_day
        },
        loan_info={
            "amount": contract_data.loan_info.amount,
            "amount_in_words": amount_in_words,
            "term_months": contract_data.loan_info.term_months,
            "repayment_period_months": contract_data.loan_info.repayment_period_months,
            "employees_created": contract_data.loan_info.employees_created,
            "annual_interest_rate": settings.ANNUAL_INTEREST_RATE,
            "purpose": contract_data.loan_info.purpose,
            "disbursement_date": contract_data.loan_info.disbursement_date.isoformat(),
            "final_repayment_date": contract_data.loan_info.final_repayment_date.isoformat()
        },
        calculated_info={
            "monthly_interest": monthly_interest,
            "principal_repayment_schedule": repayment_schedule
        },
        created_by=current_user.id,
        branch_id=current_user.branch_id,
        status=ContractStatus.PENDING  # Hợp đồng mới tạo cần chờ duyệt
    )
    
    db.add(new_contract)
    db.commit()
    db.refresh(new_contract)

    return new_contract


@router.get("", response_model=ContractListResponse)
def list_contracts(
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    status: Optional[str] = None,
    date_from: Optional[date] = None,
    date_to: Optional[date] = None,
    amount_min: Optional[int] = None,
    amount_max: Optional[int] = None,
    sort_by: str = "created_at",
    sort_order: str = "desc",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Lấy danh sách hợp đồng với tìm kiếm và lọc

    Args:
        skip: Số bản ghi bỏ qua
        limit: Số bản ghi tối đa
        search: Tìm kiếm theo số hợp đồng, tên người vay, CMND
        status: Lọc theo trạng thái
        date_from: Lọc từ ngày giải ngân
        date_to: Lọc đến ngày giải ngân
        amount_min: Lọc số tiền tối thiểu
        amount_max: Lọc số tiền tối đa
        sort_by: Sắp xếp theo (created_at, amount, term_months)
        sort_order: Thứ tự sắp xếp (asc, desc)
        db: Database session
        current_user: User hiện tại

    Returns:
        Danh sách hợp đồng với pagination
    """
    # Admin: xem tất cả
    # User: chỉ xem hợp đồng của mình
    query = db.query(Contract)

    if current_user.role.name != "ADMIN":
        query = query.filter(Contract.created_by == current_user.id)

    # Search filter
    if search:
        search_pattern = f"%{search}%"
        query = query.filter(
            (Contract.full_contract_number.ilike(search_pattern)) |
            (Contract.borrower_info['full_name'].astext.ilike(search_pattern)) |
            (Contract.borrower_info['id_card_number'].astext.ilike(search_pattern))
        )

    # Status filter
    if status:
        query = query.filter(Contract.status == status)

    # Date range filter (disbursement_date)
    if date_from:
        query = query.filter(Contract.loan_info['disbursement_date'].astext >= date_from.isoformat())
    if date_to:
        query = query.filter(Contract.loan_info['disbursement_date'].astext <= date_to.isoformat())

    # Amount range filter
    if amount_min is not None:
        query = query.filter(cast(Contract.loan_info['amount'].astext, Integer) >= amount_min)
    if amount_max is not None:
        query = query.filter(cast(Contract.loan_info['amount'].astext, Integer) <= amount_max)

    # Get total count before pagination
    total = query.count()

    # Sorting
    if sort_by == "amount":
        sort_column = cast(Contract.loan_info['amount'].astext, Integer)
    elif sort_by == "term_months":
        sort_column = cast(Contract.loan_info['term_months'].astext, Integer)
    else:  # default: created_at
        sort_column = Contract.created_at

    if sort_order == "asc":
        query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(sort_column.desc())

    # Pagination
    contracts = query.offset(skip).limit(limit).all()

    # Convert to list items
    items = []
    for contract in contracts:
        # Parse disbursement_date
        disbursement_date_str = contract.loan_info.get('disbursement_date', '')
        if isinstance(disbursement_date_str, str):
            disbursement_date = datetime.strptime(disbursement_date_str, '%Y-%m-%d').date()
        elif isinstance(disbursement_date_str, date):
            disbursement_date = disbursement_date_str
        else:
            disbursement_date = date.today()

        # Get location names with fallback
        # Try to get from calculated_info first (for new contracts)
        commune_name = contract.calculated_info.get('commune_name', '')
        village_name = contract.calculated_info.get('village_name', '')

        # If not in calculated_info, query from database (for old contracts)
        if not commune_name or not village_name:
            commune_id = contract.location_info.get('commune_id')
            village_id = contract.location_info.get('village_id')

            if commune_id and not commune_name:
                commune = db.query(Commune).filter(Commune.id == commune_id).first()
                if commune:
                    commune_name = commune.name

            if village_id and not village_name:
                village = db.query(Village).filter(Village.id == village_id).first()
                if village:
                    village_name = village.name

        items.append(ContractListItem(
            id=contract.id,
            full_contract_number=contract.full_contract_number,
            borrower_name=contract.borrower_info.get('full_name', ''),
            commune_name=commune_name,
            village_name=village_name,
            loan_amount=contract.loan_info.get('amount', 0),
            term_months=contract.loan_info.get('term_months', 0),
            disbursement_date=disbursement_date,
            status=contract.status,
            created_at=contract.created_at,
            google_doc_url=contract.google_doc_url,
            pdf_path=contract.pdf_path,
            docx_path=contract.docx_path,
            pdf_url=contract.pdf_url,
            docx_url=contract.docx_url
        ))

    return ContractListResponse(
        items=items,
        total=total,
        skip=skip,
        limit=limit
    )


@router.get("/{contract_id}", response_model=ContractResponse)
def get_contract(
    contract_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Lấy chi tiết hợp đồng

    Args:
        contract_id: ID hợp đồng
        db: Database session
        current_user: User hiện tại

    Returns:
        Chi tiết hợp đồng
    """
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contract not found"
        )

    # Check permission
    if current_user.role.name != "ADMIN" and contract.created_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this contract"
        )

    # Ensure calculated_info has location names (for old contracts)
    if not contract.calculated_info.get('province_name') or \
       not contract.calculated_info.get('commune_name') or \
       not contract.calculated_info.get('village_name'):

        # Get location IDs from location_info
        province_id = contract.location_info.get('province_id')
        commune_id = contract.location_info.get('commune_id')
        village_id = contract.location_info.get('village_id')

        # Query database for location names
        province_name = contract.calculated_info.get('province_name', '')
        commune_name = contract.calculated_info.get('commune_name', '')
        village_name = contract.calculated_info.get('village_name', '')

        if province_id and not province_name:
            province = db.query(Province).filter(Province.id == province_id).first()
            if province:
                province_name = province.name

        if commune_id and not commune_name:
            commune = db.query(Commune).filter(Commune.id == commune_id).first()
            if commune:
                commune_name = commune.name

        if village_id and not village_name:
            village = db.query(Village).filter(Village.id == village_id).first()
            if village:
                village_name = village.name

        # Update calculated_info with location names
        contract.calculated_info = {
            **contract.calculated_info,
            'province_name': province_name,
            'commune_name': commune_name,
            'village_name': village_name
        }

    return contract


@router.put("/{contract_id}", response_model=ContractResponse)
def update_contract(
    contract_id: int,
    contract_data: ContractCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Cập nhật hợp đồng

    Args:
        contract_id: ID hợp đồng
        contract_data: Dữ liệu hợp đồng mới
        db: Database session
        current_user: User hiện tại

    Returns:
        Hợp đồng đã cập nhật
    """
    # Get existing contract
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contract not found"
        )

    # Check permission - Only creator or admin can update
    if current_user.role.name != "ADMIN" and contract.created_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this contract"
        )

    # Cannot update approved contracts (only admin can)
    if contract.status == ContractStatus.APPROVED and current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot update approved contract"
        )

    try:
        # Get location data
        province = db.query(Province).filter(Province.id == contract_data.location_info.province_id).first()
        commune = db.query(Commune).filter(Commune.id == contract_data.location_info.commune_id).first()
        village = db.query(Village).filter(Village.id == contract_data.location_info.village_id).first()

        if not all([province, commune, village]):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid location data"
            )

        # Calculate business logic
        loan_service = LoanService()

        # Calculate repayment period
        repayment_period = loan_service.calculate_repayment_period(contract_data.loan_info.term_months)

        # Calculate final repayment date
        final_repayment_date = loan_service.calculate_final_repayment_date(
            contract_data.loan_info.disbursement_date,
            contract_data.loan_info.term_months
        )

        # Calculate ID card expiry
        id_card_expiry = loan_service.calculate_id_card_expiry(
            contract_data.borrower_info.date_of_birth,
            contract_data.borrower_info.id_card_issue_date
        )

        # Calculate repayment schedule
        repayment_schedule = loan_service.calculate_repayment_schedule(
            contract_data.loan_info.amount,
            contract_data.loan_info.disbursement_date,
            repayment_period,
            contract_data.loan_info.term_months
        )

        # Convert amount to text
        amount_in_words = loan_service.number_to_vietnamese_words(contract_data.loan_info.amount)

        # Format repayment schedule
        repayment_schedule_text = loan_service.format_repayment_schedule(repayment_schedule)

        # Update contract fields
        contract.branch_office_info = contract_data.branch_office_info.model_dump()

        # Convert borrower_info dates to strings
        borrower_info_dict = contract_data.borrower_info.model_dump()
        borrower_info_dict['date_of_birth'] = contract_data.borrower_info.date_of_birth.isoformat()
        borrower_info_dict['id_card_issue_date'] = contract_data.borrower_info.id_card_issue_date.isoformat()
        contract.borrower_info = borrower_info_dict

        # Convert loan_info dates to strings
        loan_info_dict = contract_data.loan_info.model_dump()
        loan_info_dict['disbursement_date'] = contract_data.loan_info.disbursement_date.isoformat()
        loan_info_dict['repayment_period_months'] = repayment_period
        loan_info_dict['final_repayment_date'] = final_repayment_date.isoformat()
        contract.loan_info = loan_info_dict

        contract.location_info = contract_data.location_info.model_dump()
        contract.calculated_info = {
            'province_name': province.name,
            'commune_name': commune.name,
            'village_name': village.name,
            'amount_in_words': amount_in_words,
            'id_card_expiry': id_card_expiry.isoformat(),
            'principal_repayment_schedule': repayment_schedule
        }

        # Clear old PDF/DOCX files since data has changed
        # Files will be regenerated when contract is approved
        contract.pdf_path = None
        contract.docx_path = None
        contract.pdf_url = None
        contract.docx_url = None

        db.commit()
        db.refresh(contract)

        return contract

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Contract update error: {str(e)}"
        )


@router.delete("/{contract_id}")
def delete_contract(
    contract_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Xóa hợp đồng (soft delete)

    Args:
        contract_id: ID hợp đồng
        db: Database session
        current_user: User hiện tại

    Returns:
        Thông báo xóa thành công
    """
    # Get existing contract
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contract not found"
        )

    # Check permission - Only admin can delete
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can delete contracts"
        )

    # Cannot delete approved contracts
    if contract.status == ContractStatus.APPROVED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete approved contract"
        )

    try:
        # Soft delete - change status to CANCELLED
        contract.status = ContractStatus.CANCELLED
        db.commit()

        return {"message": "Contract deleted successfully"}

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Contract deletion error: {str(e)}"
        )


@router.post("/{contract_id}/approve")
def approve_contract(
    contract_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Duyệt hợp đồng

    Args:
        contract_id: ID hợp đồng
        db: Database session
        current_user: User hiện tại

    Returns:
        Hợp đồng đã duyệt
    """
    # Get existing contract
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contract not found"
        )

    # Check permission - Only admin can approve
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can approve contracts"
        )

    # Can only approve pending contracts
    if contract.status != ContractStatus.PENDING:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot approve contract with status {contract.status}"
        )

    try:
        # Generate PDF/DOCX files when approving
        google_service = GoogleDocsService()
        loan_service = LoanService()

        # Get location data
        province = db.query(Province).filter(Province.id == contract.location_info['province_id']).first()
        commune = db.query(Commune).filter(Commune.id == contract.location_info['commune_id']).first()
        village = db.query(Village).filter(Village.id == contract.location_info['village_id']).first()

        # Get calculated data from contract
        amount_in_words = contract.calculated_info.get('amount_in_words', '')
        repayment_schedule = contract.calculated_info.get('principal_repayment_schedule', [])
        repayment_schedule_text = loan_service.format_repayment_schedule(repayment_schedule)

        # Calculate monthly interest
        monthly_interest = int(contract.loan_info['amount'] * settings.ANNUAL_INTEREST_RATE / 12)

        # Format dates
        date_of_birth = datetime.fromisoformat(contract.borrower_info['date_of_birth'])
        date_of_birth_str = date_of_birth.strftime("%d/%m/%Y")

        disbursement_date = datetime.fromisoformat(contract.loan_info['disbursement_date'])
        final_repayment_date = datetime.fromisoformat(contract.loan_info['final_repayment_date'])
        final_repayment_date_str = final_repayment_date.strftime("%d/%m/%Y")

        id_card_expiry_str = ""
        if 'id_card_expiry_date' in contract.borrower_info:
            id_card_expiry = datetime.fromisoformat(contract.borrower_info['id_card_expiry_date'])
            id_card_expiry_str = id_card_expiry.strftime("%d/%m/%Y")
        elif 'id_card_expiry' in contract.calculated_info:
            id_card_expiry = datetime.fromisoformat(contract.calculated_info['id_card_expiry'])
            id_card_expiry_str = id_card_expiry.strftime("%d/%m/%Y")

        # Prepare replacements
        # Get contract date info
        if hasattr(contract, 'contract_date') and contract.contract_date:
            # contract_date is already a date object from database
            if isinstance(contract.contract_date, str):
                contract_date_obj = datetime.fromisoformat(contract.contract_date)
            else:
                contract_date_obj = datetime.combine(contract.contract_date, datetime.min.time())
        else:
            contract_date_obj = datetime.now()

        # Get authorization text
        authorization_text = ""
        if contract.branch_office_info.get('has_authorization') and contract.branch_office_info.get('authorization_number'):
            authorization_text = f"theo Giấy ủy quyền số {contract.branch_office_info.get('authorization_number', '')}"

        replacements = {
            # Contract info
            "{{sohopdong}}": str(contract.contract_number) if hasattr(contract, 'contract_number') else contract.full_contract_number.split('/')[0],
            "{{namhopdong}}": str(contract.contract_year) if hasattr(contract, 'contract_year') else contract.full_contract_number.split('/')[1],
            "{{ngayhopdong}}": contract_date_obj.strftime("%d"),
            "{{thanghopdong}}": contract_date_obj.strftime("%m"),
            "{{namhopdong2}}": contract_date_obj.strftime("%Y"),

            # Branch office info
            "{{phonggiaodich}}": contract.branch_office_info.get('name', ''),
            "{{tenphonggiaodich}}": contract.branch_office_info.get('name', ''),
            "{{diachiphonggiaodich}}": contract.branch_office_info.get('address', ''),
            "{{dienthoaiphonggiaodich}}": contract.branch_office_info.get('phone', ''),
            "{{daidienphonggiaodich}}": contract.branch_office_info.get('representative_name', ''),
            "{{nguoidaidien}}": contract.branch_office_info.get('representative_name', ''),
            "{{chuvudaidienphonggiaodich}}": contract.branch_office_info.get('representative_position', ''),
            "{{chucvu}}": contract.branch_office_info.get('representative_position', ''),
            "{{giayuyquyenphonggiaodich}}": authorization_text,
            "{{giayuyquyen}}": contract.branch_office_info.get('authorization_number', '') if contract.branch_office_info.get('has_authorization') else '',

            # Borrower info
            "{{hovatennguoivay}}": contract.borrower_info.get('full_name', ''),
            "{{hovaten}}": contract.borrower_info.get('full_name', ''),
            "{{ngaythangnamsinhnguoivay}}": date_of_birth_str,
            "{{ngaysinh}}": date_of_birth_str,
            "{{thecancuoccongdan/thecancuoc}}": contract.borrower_info.get('id_card_type', ''),
            "{{sothecancuoccongdan}}": contract.borrower_info.get('id_card_number', ''),
            "{{cmnd}}": contract.borrower_info.get('id_card_number', ''),
            "{{ngaycapthecancuoc}}": datetime.fromisoformat(contract.borrower_info['id_card_issue_date']).strftime("%d/%m/%Y"),
            "{{ngaycap}}": datetime.fromisoformat(contract.borrower_info['id_card_issue_date']).strftime("%d/%m/%Y"),
            "{{noicapthecancuoc}}": contract.borrower_info.get('id_card_issue_place', ''),
            "{{noicap}}": contract.borrower_info.get('id_card_issue_place', ''),
            "{{thoihanthecancuoc}}": id_card_expiry_str,
            "{{dienthoailienhe}}": contract.borrower_info.get('phone', ''),
            "{{dienthoai}}": contract.borrower_info.get('phone', ''),
            "{{noiohienay}}": contract.borrower_info.get('current_address', ''),
            "{{diachi}}": contract.borrower_info.get('current_address', ''),
            "{{thuongtru/tamtru}}": contract.borrower_info.get('residence_type', ''),

            # Location info
            "{{tinh}}": province.name if province else '',
            "{{xa}}": commune.name if commune else '',
            "{{thon}}": village.name if village else '',

            # Loan info
            "{{sotienvaybangso}}": f"{contract.loan_info['amount']:,}",
            "{{sotien}}": f"{contract.loan_info['amount']:,}",
            "{{sotienvaybangchu}}": amount_in_words,
            "{{sotienbangchu}}": amount_in_words,
            "{{thoihanchovaythang}}": str(contract.loan_info['term_months']),
            "{{kyhan}}": str(contract.loan_info['term_months']),
            "{{mucdichsudungtienvay}}": contract.loan_info.get('purpose', ''),
            "{{mucdich}}": contract.loan_info.get('purpose', ''),
            "{{songuoitaovieclam}}": str(contract.loan_info.get('employees_created', 1)),
            "{{laisuat}}": f"{settings.ANNUAL_INTEREST_RATE * 100:.4f}",
            "{{ngaygiaingan}}": disbursement_date.strftime("%d/%m/%Y"),
            "{{thoihantrano}}": final_repayment_date_str,
            "{{laihangthang}}": f"{monthly_interest:,.0f}",
            "{{ngaytrakygoc/sotientrakygoc}}": repayment_schedule_text,
        }

        # Create Google Docs document and upload to Cloud Storage
        doc_result = google_service.create_contract_document(
            title=f"Hợp đồng {contract.full_contract_number}",
            replacements=replacements,
            contract_number=contract.full_contract_number,
            share_with_email=None
        )

        # Update contract with file URLs
        contract.google_doc_id = doc_result["document_id"]
        contract.google_doc_url = doc_result["document_url"]
        contract.pdf_path = doc_result.get("pdf_path", "")
        contract.docx_path = doc_result.get("docx_path", "")
        contract.pdf_url = doc_result.get("pdf_url", "")
        contract.docx_url = doc_result.get("docx_url", "")

        # Approve contract
        contract.status = ContractStatus.APPROVED
        db.commit()
        db.refresh(contract)

        return contract

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Contract approval error: {str(e)}"
        )


@router.post("/{contract_id}/reject")
def reject_contract(
    contract_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Từ chối hợp đồng

    Args:
        contract_id: ID hợp đồng
        db: Database session
        current_user: User hiện tại

    Returns:
        Hợp đồng đã từ chối
    """
    # Get existing contract
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contract not found"
        )

    # Check permission - Only admin can reject
    if current_user.role.name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can reject contracts"
        )

    # Can only reject pending contracts
    if contract.status != ContractStatus.PENDING:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot reject contract with status {contract.status}"
        )

    try:
        contract.status = ContractStatus.REJECTED
        db.commit()
        db.refresh(contract)

        return contract

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Contract rejection error: {str(e)}"
        )

