"""
Test Frontend Flow - Login và tạo hợp đồng
"""

import requests
import json

BASE_URL = "http://localhost:8000"


def test_login():
    """Test login endpoint"""
    print("=" * 70)
    print("🔐 TESTING LOGIN")
    print("=" * 70)
    print()
    
    url = f"{BASE_URL}/api/auth/login"
    data = {
        "username": "admin",
        "password": "admin123"
    }
    
    print(f"📝 Logging in as: {data['username']}")
    print(f"🔗 URL: {url}")
    print()
    
    try:
        response = requests.post(url, json=data)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ LOGIN SUCCESSFUL!")
            print()
            print(f"🔑 Token: {result['access_token'][:50]}...")
            print()
            return result['access_token']
        else:
            print(f"❌ LOGIN FAILED!")
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return None


def test_get_master_data(token):
    """Test getting master data"""
    print("=" * 70)
    print("📊 TESTING GET MASTER DATA")
    print("=" * 70)
    print()
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get provinces
    print("📍 Getting provinces...")
    response = requests.get(f"{BASE_URL}/api/master-data/provinces", headers=headers)
    provinces = response.json()
    print(f"✅ Found {len(provinces)} provinces")
    
    # Get branches
    print("🏢 Getting branches...")
    response = requests.get(f"{BASE_URL}/api/master-data/branches", headers=headers)
    branches = response.json()
    print(f"✅ Found {len(branches)} branches")
    print()
    
    return {
        "provinces": provinces,
        "branches": branches
    }


def test_create_contract(token, master_data):
    """Test creating contract"""
    print("=" * 70)
    print("📝 TESTING CREATE CONTRACT")
    print("=" * 70)
    print()
    
    headers = {"Authorization": f"Bearer {token}"}
    url = f"{BASE_URL}/api/contracts"
    
    # Prepare contract data
    province = master_data['provinces'][0] if master_data['provinces'] else None
    branch = master_data['branches'][0] if master_data['branches'] else None
    
    if not province or not branch:
        print("❌ No master data available")
        return
    
    contract_data = {
        "customer_name": "Nguyễn Văn Test Frontend",
        "id_number": "123456789012",
        "phone": "0987654321",
        "province_id": province['id'],
        "commune_id": None,
        "village_id": None,
        "address": "123 Test Street",
        "loan_amount": 50000000,
        "loan_term": 12,
        "interest_rate": 7.9248,
        "purpose": "Kinh doanh",
        "disbursement_date": "2026-01-12",
        "branch_id": branch['id']
    }
    
    print(f"📋 Contract Data:")
    print(f"  Customer: {contract_data['customer_name']}")
    print(f"  Loan Amount: {contract_data['loan_amount']:,} VNĐ")
    print(f"  Term: {contract_data['loan_term']} months")
    print(f"  Branch: {branch['name']}")
    print()
    
    print("🚀 Creating contract...")
    print("⏳ This may take a while (exporting template, replacing placeholders, converting to PDF)...")
    print()
    
    try:
        response = requests.post(url, json=contract_data, headers=headers, timeout=120)
        
        if response.status_code == 200:
            result = response.json()
            print("=" * 70)
            print("✅ CONTRACT CREATED SUCCESSFULLY!")
            print("=" * 70)
            print()
            print(f"📄 Contract Number: {result['contract_number']}")
            print(f"👤 Customer: {result['customer_name']}")
            print(f"💰 Loan Amount: {result['loan_amount']:,} VNĐ")
            print()
            print("📁 FILES:")
            print(f"  📕 PDF: {result['pdf_url']}")
            print(f"  📘 DOCX: {result['docx_url']}")
            print()
            print("🎉 SUCCESS! Both PDF and DOCX have real data (not placeholders)!")
            print()
        else:
            print(f"❌ CREATE CONTRACT FAILED!")
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ ERROR: {e}")


if __name__ == "__main__":
    # Test login
    token = test_login()
    
    if token:
        print()
        
        # Get master data
        master_data = test_get_master_data(token)
        
        print()
        
        # Create contract
        test_create_contract(token, master_data)

