"""
Test LoanService
"""

from datetime import date
from app.services.loan_service import LoanService

def test_repayment_period():
    """Test calculate_repayment_period"""
    print("=" * 70)
    print("🧪 TEST CALCULATE REPAYMENT PERIOD")
    print("=" * 70)
    print()
    
    test_cases = [
        (6, 6, "6 tháng -> trả một lần"),
        (12, 12, "12 tháng -> trả một lần"),
        (24, 24, "24 tháng -> 24 tháng/kỳ"),
        (36, 24, "36 tháng -> 24 tháng/kỳ"),
        (60, 24, "60 tháng -> 24 tháng/kỳ"),
        (72, 36, "72 tháng -> 36 tháng/kỳ"),
        (120, 36, "120 tháng -> 36 tháng/kỳ"),
    ]
    
    for term, expected, description in test_cases:
        result = LoanService.calculate_repayment_period(term)
        status = "✅" if result == expected else "❌"
        print(f"{status} {description}: {result} tháng/kỳ")
    
    print()


def test_final_repayment_date():
    """Test calculate_final_repayment_date"""
    print("=" * 70)
    print("🧪 TEST CALCULATE FINAL REPAYMENT DATE")
    print("=" * 70)
    print()
    
    test_cases = [
        (date(2026, 1, 12), 12, date(2027, 1, 12), "12 tháng"),
        (date(2026, 1, 12), 24, date(2028, 1, 12), "24 tháng"),
        (date(2026, 1, 12), 36, date(2029, 1, 12), "36 tháng"),
    ]
    
    for disbursement, term, expected, description in test_cases:
        result = LoanService.calculate_final_repayment_date(disbursement, term)
        status = "✅" if result == expected else "❌"
        print(f"{status} {description}: {disbursement} + {term} tháng = {result}")
    
    print()


def test_number_to_words():
    """Test number_to_vietnamese_words"""
    print("=" * 70)
    print("🧪 TEST NUMBER TO VIETNAMESE WORDS")
    print("=" * 70)
    print()
    
    test_cases = [
        (0, "Không đồng"),
        (1, "Một đồng"),
        (10, "Mười đồng"),
        (15, "Mười lăm đồng"),
        (21, "Hai mươi mốt đồng"),
        (25, "Hai mươi lăm đồng"),
        (100, "Một trăm đồng"),
        (105, "Một trăm lẻ năm đồng"),
        (1000, "Một nghìn đồng"),
        (10000, "Mười nghìn đồng"),
        (100000, "Một trăm nghìn đồng"),
        (1000000, "Một triệu đồng"),
        (10000000, "Mười triệu đồng"),
        (50000000, "Năm mươi triệu đồng"),
        (100000000, "Một trăm triệu đồng"),
        (123456789, "Một trăm hai mươi ba triệu bốn trăm năm mươi sáu nghìn bảy trăm tám mươi chín đồng"),
        (1000000000, "Một tỷ đồng"),
    ]
    
    for number, expected in test_cases:
        result = LoanService.number_to_vietnamese_words(number)
        status = "✅" if result == expected else "❌"
        print(f"{status} {number:>12,} -> {result}")
        if result != expected:
            print(f"   Expected: {expected}")
    
    print()


if __name__ == "__main__":
    test_repayment_period()
    test_final_repayment_date()
    test_number_to_words()
    
    print("=" * 70)
    print("🎉 ALL TESTS COMPLETED!")
    print("=" * 70)

