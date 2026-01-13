"""
Script để test các services
"""

from datetime import date
from app.services import CalculationService, NumberService, GoogleDocsService
from app.core.config import settings

def test_calculation_service():
    print("=" * 60)
    print("🧮 TESTING CALCULATION SERVICE")
    print("=" * 60)
    
    calc = CalculationService()
    
    # Test 1: Calculate age
    print("\n📅 Test 1: Calculate age")
    dob = date(1990, 5, 15)
    age = calc.calculate_age(dob, date(2024, 1, 11))
    print(f"   Date of birth: {dob}")
    print(f"   Age on 2024-01-11: {age} tuổi")
    
    # Test 2: ID card expiry
    print("\n🆔 Test 2: ID card expiry")
    test_cases = [
        (date(2000, 1, 1), date(2020, 1, 1)),  # 20 tuổi -> 25
        (date(1990, 1, 1), date(2020, 1, 1)),  # 30 tuổi -> 40
        (date(1980, 1, 1), date(2020, 1, 1)),  # 40 tuổi -> 60
        (date(1960, 1, 1), date(2020, 1, 1)),  # 60 tuổi -> Không TH
    ]
    
    for dob, issue_date in test_cases:
        age_at_issue = calc.calculate_age(dob, issue_date)
        expiry = calc.calculate_id_card_expiry(dob, issue_date)
        print(f"   DOB: {dob}, Issue: {issue_date} (Age: {age_at_issue}) -> Expiry: {expiry}")
    
    # Test 3: Monthly interest
    print("\n💰 Test 3: Monthly interest")
    principal = 50000000
    rate = settings.ANNUAL_INTEREST_RATE
    monthly_interest = calc.calculate_monthly_interest(principal, rate)
    print(f"   Principal: {principal:,} VNĐ")
    print(f"   Annual rate: {rate * 100:.4f}%")
    print(f"   Monthly interest: {monthly_interest:,.0f} VNĐ")
    
    # Test 4: Principal repayment schedule
    print("\n📊 Test 4: Principal repayment schedule")
    test_terms = [12, 24, 72]
    disbursement_date = date(2024, 1, 15)
    
    for term in test_terms:
        schedule = calc.calculate_principal_repayment_schedule(
            principal, term, disbursement_date
        )
        print(f"\n   Term: {term} months")
        for payment in schedule:
            print(f"      Period {payment['period']}: {payment['date']} - {payment['amount']:,.0f} VNĐ")
    
    print("\n✅ Calculation Service tests completed!")

def test_number_service():
    print("\n" + "=" * 60)
    print("🔢 TESTING NUMBER SERVICE")
    print("=" * 60)
    
    num_service = NumberService()
    
    test_numbers = [
        0,
        5,
        15,
        25,
        100,
        1000,
        10000,
        100000,
        1000000,
        50000000,
        200000000
    ]
    
    for num in test_numbers:
        text = num_service.number_to_text(num)
        formatted = num_service.format_currency(num)
        print(f"   {formatted:>15} = {text}")
    
    print("\n✅ Number Service tests completed!")

def test_google_docs_service():
    print("\n" + "=" * 60)
    print("📄 TESTING GOOGLE DOCS SERVICE")
    print("=" * 60)
    
    try:
        docs_service = GoogleDocsService()
        print("✅ Google Docs Service initialized successfully!")
        print(f"   Template ID: {docs_service.template_id}")
        print(f"   Service Account: {docs_service.credentials.service_account_email}")
        
        # Note: Không test tạo document thật để tránh tốn quota
        print("\n⚠️  Skipping actual document creation to save quota")
        print("   Service is ready to use!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_calculation_service()
    test_number_service()
    test_google_docs_service()
    
    print("\n" + "=" * 60)
    print("🎉 ALL SERVICES TESTS COMPLETED!")
    print("=" * 60)

