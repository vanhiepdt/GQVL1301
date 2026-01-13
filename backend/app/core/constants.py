"""
Application constants
"""

# User Roles
class UserRole:
    ADMIN = "ADMIN"
    USER = "USER"


# Contract Status
class ContractStatus:
    PENDING = "PENDING"  # Chờ duyệt
    APPROVED = "APPROVED"  # Đã duyệt
    REJECTED = "REJECTED"  # Từ chối
    CANCELLED = "CANCELLED"  # Đã hủy


# ID Card Expiry Age Milestones
class IDCardAgeMillestone:
    AGE_25 = 25
    AGE_40 = 40
    AGE_60 = 60
    NO_EXPIRY_AGE = 58  # >= 58 tuổi khi cấp thì không có thời hạn


# Loan Term Thresholds (months)
class LoanTermThreshold:
    SHORT_TERM = 12  # <= 12 months
    MEDIUM_TERM = 60  # 13-60 months
    LONG_TERM = 120  # 61-120 months


# Principal Repayment Periods (months)
class PrincipalRepaymentPeriod:
    SHORT_TERM = 0  # Trả 1 lần khi đến hạn
    MEDIUM_TERM = 24  # Trả mỗi 24 tháng
    LONG_TERM = 36  # Trả mỗi 36 tháng


# Gender
class Gender:
    MALE = "Nam"
    FEMALE = "Nữ"


# Contract Number Format
CONTRACT_NUMBER_FORMAT = "{number:03d}/{year}/HĐ-TD"  # 001/2024/HĐ-TD

