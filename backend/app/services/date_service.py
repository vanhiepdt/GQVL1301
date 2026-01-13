"""
Date calculation service
"""

from datetime import date, timedelta
from dateutil.relativedelta import relativedelta
from sqlalchemy.orm import Session
from app.models import Village, Settings


class DateService:
    """Service for calculating default dates"""
    
    @staticmethod
    def calculate_default_disbursement_date(village_id: int, db: Session) -> date:
        """
        Tính ngày giải ngân mặc định dựa trên thôn/bản
        
        Logic:
        - Lấy ngày giải ngân của thôn/bản (disbursement_day)
        - Tháng hiện tại
        - Nếu ngày < ngày hiện tại → lấy tháng sau
        
        Args:
            village_id: ID của thôn/bản
            db: Database session
            
        Returns:
            Ngày giải ngân mặc định
        """
        # Get village
        village = db.query(Village).filter(Village.id == village_id).first()
        if not village:
            return date.today()
        
        today = date.today()
        disbursement_day = village.disbursement_day
        
        # Try current month first
        try:
            disbursement_date = date(today.year, today.month, disbursement_day)
        except ValueError:
            # If day is invalid for current month (e.g., Feb 30), use last day of month
            next_month = today + relativedelta(months=1)
            disbursement_date = date(today.year, today.month, 1) + relativedelta(months=1, days=-1)
        
        # If disbursement date is in the past, use next month
        if disbursement_date < today:
            try:
                next_month = today + relativedelta(months=1)
                disbursement_date = date(next_month.year, next_month.month, disbursement_day)
            except ValueError:
                # If day is invalid for next month, use last day of next month
                disbursement_date = date(next_month.year, next_month.month, 1) + relativedelta(months=1, days=-1)
        
        return disbursement_date
    
    @staticmethod
    def calculate_default_contract_date(disbursement_date: date, db: Session) -> date:
        """
        Tính ngày hợp đồng mặc định dựa trên ngày giải ngân và cấu hình
        
        Logic:
        - Ngày hợp đồng = Ngày giải ngân - số ngày cấu hình
        
        Args:
            disbursement_date: Ngày giải ngân
            db: Database session
            
        Returns:
            Ngày hợp đồng mặc định
        """
        # Get days_before_disbursement setting
        setting = db.query(Settings).filter(Settings.key == "days_before_disbursement").first()
        if not setting:
            days_before = 3  # Default 3 days
        else:
            try:
                days_before = int(setting.value)
            except ValueError:
                days_before = 3
        
        contract_date = disbursement_date - timedelta(days=days_before)
        return contract_date
    
    @staticmethod
    def calculate_default_dates(village_id: int, db: Session) -> dict:
        """
        Tính cả ngày giải ngân và ngày hợp đồng mặc định
        
        Args:
            village_id: ID của thôn/bản
            db: Database session
            
        Returns:
            Dict với disbursement_date và contract_date
        """
        disbursement_date = DateService.calculate_default_disbursement_date(village_id, db)
        contract_date = DateService.calculate_default_contract_date(disbursement_date, db)
        
        return {
            "disbursement_date": disbursement_date,
            "contract_date": contract_date
        }

