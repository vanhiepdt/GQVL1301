"""
Calculation Service - Tính toán nghiệp vụ
"""

from datetime import date, timedelta
from dateutil.relativedelta import relativedelta
from typing import List, Dict, Optional, Union
from app.core.constants import (
    IDCardAgeMillestone,
    LoanTermThreshold,
    PrincipalRepaymentPeriod
)
import math


class CalculationService:
    """Service for business calculations"""
    
    @staticmethod
    def calculate_age(date_of_birth: date, reference_date: date = None) -> int:
        """
        Tính tuổi
        
        Args:
            date_of_birth: Ngày sinh
            reference_date: Ngày tham chiếu (mặc định: hôm nay)
            
        Returns:
            Tuổi (số nguyên)
        """
        if reference_date is None:
            reference_date = date.today()
        
        age = reference_date.year - date_of_birth.year
        
        # Adjust if birthday hasn't occurred yet this year
        if (reference_date.month, reference_date.day) < (date_of_birth.month, date_of_birth.day):
            age -= 1
        
        return age
    
    @staticmethod
    def calculate_id_card_expiry(
        date_of_birth: date,
        issue_date: date
    ) -> Union[date, str]:
        """
        Tính thời hạn CCCD theo quy định:
        - < 23 tuổi khi cấp: hết hạn khi 25 tuổi
        - 23-37 tuổi khi cấp: hết hạn khi 40 tuổi
        - 38-57 tuổi khi cấp: hết hạn khi 60 tuổi
        - >= 58 tuổi khi cấp: không thời hạn
        
        Args:
            date_of_birth: Ngày sinh
            issue_date: Ngày cấp CCCD
            
        Returns:
            Ngày hết hạn hoặc "Không thời hạn"
        """
        age_at_issue = CalculationService.calculate_age(date_of_birth, issue_date)
        
        if age_at_issue >= IDCardAgeMillestone.NO_EXPIRY_AGE:
            return "Không thời hạn"
        elif age_at_issue >= 38:
            # Hết hạn khi 60 tuổi
            expiry_date = date_of_birth + relativedelta(years=IDCardAgeMillestone.AGE_60)
        elif age_at_issue >= 23:
            # Hết hạn khi 40 tuổi
            expiry_date = date_of_birth + relativedelta(years=IDCardAgeMillestone.AGE_40)
        else:
            # Hết hạn khi 25 tuổi
            expiry_date = date_of_birth + relativedelta(years=IDCardAgeMillestone.AGE_25)
        
        return expiry_date
    
    @staticmethod
    def calculate_monthly_interest(principal: float, annual_rate: float) -> float:
        """
        Tính lãi hàng tháng
        
        Args:
            principal: Số tiền vay
            annual_rate: Lãi suất năm (0.079248 = 7.9248%)
            
        Returns:
            Lãi hàng tháng
        """
        monthly_interest = (principal * annual_rate) / 12
        return round(monthly_interest, 0)  # Làm tròn đến đồng
    
    @staticmethod
    def calculate_principal_repayment_schedule(
        principal: float,
        term_months: int,
        disbursement_date: date
    ) -> List[Dict]:
        """
        Tính lịch trả nợ gốc theo quy định:
        - <= 12 tháng: trả 1 lần khi đến hạn
        - 13-60 tháng: trả mỗi 24 tháng
        - 61-120 tháng: trả mỗi 36 tháng
        
        Args:
            principal: Số tiền vay
            term_months: Thời hạn (tháng)
            disbursement_date: Ngày giải ngân
            
        Returns:
            Danh sách lịch trả: [{"period": 1, "date": "2024-01-15", "amount": 50000000}, ...]
        """
        schedule = []
        
        if term_months <= LoanTermThreshold.SHORT_TERM:
            # Trả 1 lần khi đến hạn
            maturity_date = disbursement_date + relativedelta(months=term_months)
            schedule.append({
                "period": 1,
                "date": maturity_date.isoformat(),
                "amount": principal
            })
        
        elif term_months <= LoanTermThreshold.MEDIUM_TERM:
            # Trả mỗi 24 tháng
            period_months = PrincipalRepaymentPeriod.MEDIUM_TERM
            num_periods = math.ceil(term_months / period_months)
            amount_per_period = round(principal / num_periods, 0)
            
            for i in range(1, num_periods + 1):
                payment_date = disbursement_date + relativedelta(months=i * period_months)
                
                # Kỳ cuối cùng: trả số tiền còn lại
                if i == num_periods:
                    amount = principal - (amount_per_period * (num_periods - 1))
                else:
                    amount = amount_per_period
                
                schedule.append({
                    "period": i,
                    "date": payment_date.isoformat(),
                    "amount": amount
                })
        
        else:  # 61-120 tháng
            # Trả mỗi 36 tháng
            period_months = PrincipalRepaymentPeriod.LONG_TERM
            num_periods = math.ceil(term_months / period_months)
            amount_per_period = round(principal / num_periods, 0)
            
            for i in range(1, num_periods + 1):
                payment_date = disbursement_date + relativedelta(months=i * period_months)
                
                # Kỳ cuối cùng: trả số tiền còn lại
                if i == num_periods:
                    amount = principal - (amount_per_period * (num_periods - 1))
                else:
                    amount = amount_per_period
                
                schedule.append({
                    "period": i,
                    "date": payment_date.isoformat(),
                    "amount": amount
                })
        
        return schedule

