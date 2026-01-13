"""
Script để test tạo hợp đồng qua API
"""

import requests
import json
from datetime import date, timedelta

# API base URL
BASE_URL = "http://localhost:8000/api"

def test_create_contract():
    print("=" * 60)
    print("📝 TESTING CONTRACT CREATION")
    print("=" * 60)
    
    # Step 1: Login
    print("\n🔐 Step 1: Login...")
    login_response = requests.post(
        f"{BASE_URL}/auth/login",
        json={
            "username": "admin",
            "password": "admin123"
        }
    )
    
    if login_response.status_code != 200:
        print(f"❌ Login failed: {login_response.text}")
        return False
    
    token = login_response.json()["access_token"]
    print(f"✅ Login successful!")
    print(f"   Token: {token[:50]}...")
    
    # Headers with token
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Step 2: Create contract
    print("\n📄 Step 2: Creating contract...")
    
    # Prepare contract data
    today = date.today()
    disbursement_date = today + timedelta(days=7)  # 7 ngày sau
    
    contract_data = {
        "borrower_info": {
            "full_name": "Nguyễn Văn A",
            "id_card_number": "001234567890",
            "id_card_issue_date": "2020-01-15",
            "id_card_issue_place": "Cục Cảnh sát quản lý hành chính về trật tự xã hội",
            "date_of_birth": "1990-05-20",
            "gender": "Nam",
            "phone": "0123456789",
            "current_address": "Thôn 1, Xã XYZ, Tỉnh ABC"
        },
        "loan_info": {
            "amount": 50000000,
            "term_months": 24,
            "purpose": "Sản xuất nông nghiệp",
            "disbursement_date": disbursement_date.isoformat()
        },
        "location_info": {
            "province_id": 1,
            "commune_id": 1,
            "village_id": 1
        }
    }
    
    print("\n📋 Contract data:")
    print(f"   Borrower: {contract_data['borrower_info']['full_name']}")
    print(f"   Amount: {contract_data['loan_info']['amount']:,} VNĐ")
    print(f"   Term: {contract_data['loan_info']['term_months']} months")
    print(f"   Disbursement: {contract_data['loan_info']['disbursement_date']}")
    
    # Send request
    create_response = requests.post(
        f"{BASE_URL}/contracts",
        headers=headers,
        json=contract_data
    )
    
    if create_response.status_code != 201:
        print(f"\n❌ Contract creation failed!")
        print(f"   Status: {create_response.status_code}")
        print(f"   Error: {create_response.text}")
        return False
    
    contract = create_response.json()
    print(f"\n✅ Contract created successfully!")
    print(f"   Contract Number: {contract['full_contract_number']}")
    print(f"   Contract ID: {contract['id']}")
    print(f"   Google Doc ID: {contract['google_doc_id']}")
    print(f"   Status: {contract['status']}")
    
    # Step 3: Get contract details
    print(f"\n📖 Step 3: Getting contract details...")
    
    get_response = requests.get(
        f"{BASE_URL}/contracts/{contract['id']}",
        headers=headers
    )
    
    if get_response.status_code != 200:
        print(f"❌ Failed to get contract: {get_response.text}")
        return False
    
    contract_detail = get_response.json()
    print(f"✅ Contract details retrieved!")
    print(f"\n📊 Calculated Info:")
    print(f"   Monthly Interest: {contract_detail['calculated_info']['monthly_interest']:,} VNĐ")
    print(f"   Repayment Schedule:")
    for payment in contract_detail['calculated_info']['principal_repayment_schedule']:
        print(f"      Period {payment['period']}: {payment['date']} - {payment['amount']:,} VNĐ")
    
    # Step 4: List contracts
    print(f"\n📋 Step 4: Listing all contracts...")
    
    list_response = requests.get(
        f"{BASE_URL}/contracts",
        headers=headers
    )
    
    if list_response.status_code != 200:
        print(f"❌ Failed to list contracts: {list_response.text}")
        return False
    
    contracts = list_response.json()
    print(f"✅ Found {len(contracts)} contract(s)")
    for c in contracts:
        print(f"   - {c['full_contract_number']}: {c['borrower_name']} - {c['loan_amount']:,} VNĐ")
    
    print("\n" + "=" * 60)
    print("🎉 ALL TESTS PASSED!")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    success = test_create_contract()
    exit(0 if success else 1)

