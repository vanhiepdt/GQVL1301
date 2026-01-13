"""
Test Validation và Error Handling cho Contract API
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000/api"

# Test data
VALID_CONTRACT_DATA = {
    "borrower_info": {
        "full_name": "Nguyễn Văn A",
        "id_card_number": "001234567890",
        "id_card_issue_date": "2020-01-15",
        "id_card_issue_place": "Cục Cảnh sát ĐKQL cư trú và DLQG về dân cư",
        "date_of_birth": "1990-05-20",
        "gender": "Nam",
        "phone": "0912345678",
        "current_address": "123 Đường ABC, Phường XYZ"
    },
    "location_info": {
        "province_id": 1,
        "commune_id": 1,
        "village_id": 1
    },
    "loan_info": {
        "amount": 50000000,
        "term_months": 24,
        "purpose": "Mục đích vay vốn",
        "disbursement_date": (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
    }
}

def login():
    """Login và lấy token"""
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"username": "admin", "password": "admin123"}
    )
    if response.status_code == 200:
        return response.json()["access_token"]
    return None

def test_case(name, test_func):
    """Wrapper để chạy test case"""
    print(f"\n{'='*60}")
    print(f"🧪 TEST: {name}")
    print(f"{'='*60}")
    try:
        test_func()
        print(f"✅ PASSED")
    except AssertionError as e:
        print(f"❌ FAILED: {e}")
    except Exception as e:
        print(f"❌ ERROR: {e}")

def test_loan_amount_exceeds_max():
    """Test: Số tiền vay vượt quá giới hạn"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["loan_info"] = data["loan_info"].copy()
    data["loan_info"]["amount"] = 300000000  # Vượt quá 200M
    
    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    assert response.status_code == 400, "Should return 400 Bad Request"
    assert "exceeds maximum" in response.json()["detail"].lower(), "Should mention exceeds maximum"

def test_loan_term_exceeds_max():
    """Test: Kỳ hạn vượt quá giới hạn"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["loan_info"] = data["loan_info"].copy()
    data["loan_info"]["term_months"] = 150  # Vượt quá 120 tháng
    
    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    assert response.status_code == 400, "Should return 400 Bad Request"
    assert "exceeds maximum" in response.json()["detail"].lower(), "Should mention exceeds maximum"

def test_invalid_province():
    """Test: Province ID không tồn tại"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["location_info"] = data["location_info"].copy()
    data["location_info"]["province_id"] = 9999  # ID không tồn tại
    
    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    assert response.status_code == 400, "Should return 400 Bad Request"
    assert "invalid location" in response.json()["detail"].lower(), "Should mention invalid location"

def test_invalid_commune():
    """Test: Commune ID không tồn tại"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["location_info"] = data["location_info"].copy()
    data["location_info"]["commune_id"] = 9999  # ID không tồn tại
    
    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    assert response.status_code == 400, "Should return 400 Bad Request"
    assert "invalid location" in response.json()["detail"].lower(), "Should mention invalid location"

def test_invalid_village():
    """Test: Village ID không tồn tại"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["location_info"] = data["location_info"].copy()
    data["location_info"]["village_id"] = 9999  # ID không tồn tại
    
    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 400, "Should return 400 Bad Request"
    assert "invalid location" in response.json()["detail"].lower(), "Should mention invalid location"

def test_no_authentication():
    """Test: Không có token authentication"""
    data = VALID_CONTRACT_DATA.copy()

    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data
    )

    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 401, "Should return 401 Unauthorized"

def test_invalid_token():
    """Test: Token không hợp lệ"""
    data = VALID_CONTRACT_DATA.copy()

    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": "Bearer invalid_token_xyz"}
    )

    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 401, "Should return 401 Unauthorized"

def test_negative_loan_amount():
    """Test: Số tiền vay âm"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["loan_info"] = data["loan_info"].copy()
    data["loan_info"]["amount"] = -1000000

    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )

    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 422, "Should return 422 Validation Error"

def test_zero_loan_amount():
    """Test: Số tiền vay = 0"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["loan_info"] = data["loan_info"].copy()
    data["loan_info"]["amount"] = 0

    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )

    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 422, "Should return 422 Validation Error"

def test_negative_loan_term():
    """Test: Kỳ hạn âm"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["loan_info"] = data["loan_info"].copy()
    data["loan_info"]["term_months"] = -12

    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )

    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 422, "Should return 422 Validation Error"

def test_missing_required_field():
    """Test: Thiếu trường bắt buộc"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["borrower_info"] = data["borrower_info"].copy()
    del data["borrower_info"]["full_name"]  # Xóa trường bắt buộc

    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )

    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 422, "Should return 422 Validation Error"

def test_invalid_date_format():
    """Test: Format ngày tháng không hợp lệ"""
    token = login()
    data = VALID_CONTRACT_DATA.copy()
    data["borrower_info"] = data["borrower_info"].copy()
    data["borrower_info"]["date_of_birth"] = "invalid-date"

    response = requests.post(
        f"{BASE_URL}/contracts",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )

    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 422, "Should return 422 Validation Error"

def test_get_nonexistent_contract():
    """Test: Lấy contract không tồn tại"""
    token = login()

    response = requests.get(
        f"{BASE_URL}/contracts/99999",
        headers={"Authorization": f"Bearer {token}"}
    )

    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 404, "Should return 404 Not Found"

if __name__ == "__main__":
    print("=" * 60)
    print("🧪 VALIDATION & ERROR HANDLING TESTS")
    print("=" * 60)

    # Run all tests
    test_case("1. Loan Amount Exceeds Maximum", test_loan_amount_exceeds_max)
    test_case("2. Loan Term Exceeds Maximum", test_loan_term_exceeds_max)
    test_case("3. Invalid Province ID", test_invalid_province)
    test_case("4. Invalid Commune ID", test_invalid_commune)
    test_case("5. Invalid Village ID", test_invalid_village)
    test_case("6. No Authentication Token", test_no_authentication)
    test_case("7. Invalid Authentication Token", test_invalid_token)
    test_case("8. Negative Loan Amount", test_negative_loan_amount)
    test_case("9. Zero Loan Amount", test_zero_loan_amount)
    test_case("10. Negative Loan Term", test_negative_loan_term)
    test_case("11. Missing Required Field", test_missing_required_field)
    test_case("12. Invalid Date Format", test_invalid_date_format)
    test_case("13. Get Non-existent Contract", test_get_nonexistent_contract)

    print("\n" + "=" * 60)
    print("🎉 ALL VALIDATION TESTS COMPLETED!")
    print("=" * 60)

