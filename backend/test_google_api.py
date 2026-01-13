"""
Script để test kết nối với Google Docs API và Google Drive API

Chạy script này sau khi:
1. Đã tạo service-account-key.json
2. Đã tạo template Google Docs
3. Đã share template với Service Account
4. Đã cập nhật GOOGLE_DOCS_TEMPLATE_ID trong .env
"""

import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
SERVICE_ACCOUNT_FILE = 'service-account-key.json'
SCOPES = [
    'https://www.googleapis.com/auth/documents',
    'https://www.googleapis.com/auth/drive'
]
TEMPLATE_ID = os.getenv('GOOGLE_DOCS_TEMPLATE_ID')

def test_connection():
    """Test kết nối với Google APIs"""
    
    print("=" * 60)
    print("🧪 TESTING GOOGLE APIS CONNECTION")
    print("=" * 60)
    
    # Step 1: Check service account file
    print("\n📁 Step 1: Checking service account file...")
    if not os.path.exists(SERVICE_ACCOUNT_FILE):
        print(f"❌ ERROR: File '{SERVICE_ACCOUNT_FILE}' không tồn tại!")
        print(f"   Vui lòng download file từ Google Cloud Console")
        print(f"   và đặt vào thư mục backend/")
        return False
    print(f"✅ File '{SERVICE_ACCOUNT_FILE}' tồn tại")
    
    # Step 2: Load credentials
    print("\n🔑 Step 2: Loading credentials...")
    try:
        credentials = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE,
            scopes=SCOPES
        )
        print(f"✅ Credentials loaded successfully")
        print(f"   Service Account: {credentials.service_account_email}")
    except Exception as e:
        print(f"❌ ERROR: Không thể load credentials: {e}")
        return False
    
    # Step 3: Build API clients
    print("\n🔌 Step 3: Building API clients...")
    try:
        docs_service = build('docs', 'v1', credentials=credentials)
        drive_service = build('drive', 'v3', credentials=credentials)
        print("✅ API clients built successfully")
    except Exception as e:
        print(f"❌ ERROR: Không thể build API clients: {e}")
        return False
    
    # Step 4: Check template ID
    print("\n📄 Step 4: Checking template ID...")
    if not TEMPLATE_ID:
        print("❌ ERROR: GOOGLE_DOCS_TEMPLATE_ID chưa được set trong .env")
        print("   Vui lòng copy Template ID từ URL Google Docs")
        print("   và thêm vào file .env")
        return False
    print(f"✅ Template ID: {TEMPLATE_ID}")
    
    # Step 5: Test access to template
    print("\n🔍 Step 5: Testing access to template...")
    try:
        document = docs_service.documents().get(documentId=TEMPLATE_ID).execute()
        print(f"✅ Template access successful!")
        print(f"   Title: {document.get('title')}")
        print(f"   Document ID: {document.get('documentId')}")
    except HttpError as error:
        print(f"❌ ERROR: Không thể truy cập template: {error}")
        if error.resp.status == 404:
            print("   → Template không tồn tại hoặc chưa được share với Service Account")
            print(f"   → Vui lòng share template với: {credentials.service_account_email}")
        elif error.resp.status == 403:
            print("   → Service Account không có quyền truy cập")
            print(f"   → Vui lòng share template với quyền 'Editor': {credentials.service_account_email}")
        return False
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False
    
    # Step 6: Test copy template
    print("\n📋 Step 6: Testing copy template...")
    try:
        copy_request = {
            'name': 'TEST - Copy Template'
        }
        copied_file = drive_service.files().copy(
            fileId=TEMPLATE_ID,
            body=copy_request
        ).execute()
        
        copied_id = copied_file['id']
        print(f"✅ Template copied successfully!")
        print(f"   New Document ID: {copied_id}")
        print(f"   URL: https://docs.google.com/document/d/{copied_id}/edit")
        
        # Clean up: Delete test copy
        print("\n🗑️  Cleaning up: Deleting test copy...")
        drive_service.files().delete(fileId=copied_id).execute()
        print("✅ Test copy deleted")
        
    except HttpError as error:
        print(f"❌ ERROR: Không thể copy template: {error}")
        return False
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False
    
    # Step 7: Test replace text
    print("\n✏️  Step 7: Testing text replacement...")
    try:
        # Create a test copy
        copy_request = {'name': 'TEST - Replace Text'}
        test_doc = drive_service.files().copy(
            fileId=TEMPLATE_ID,
            body=copy_request
        ).execute()
        test_doc_id = test_doc['id']
        
        # Replace a placeholder
        requests = [{
            'replaceAllText': {
                'containsText': {
                    'text': '{{sohopdong}}',
                    'matchCase': True
                },
                'replaceText': '001'
            }
        }]
        
        docs_service.documents().batchUpdate(
            documentId=test_doc_id,
            body={'requests': requests}
        ).execute()
        
        print(f"✅ Text replacement successful!")
        print(f"   Test Document URL: https://docs.google.com/document/d/{test_doc_id}/edit")
        print(f"   → Bạn có thể mở link trên để xem kết quả")
        
        # Clean up
        print("\n🗑️  Cleaning up: Deleting test document...")
        drive_service.files().delete(fileId=test_doc_id).execute()
        print("✅ Test document deleted")
        
    except Exception as e:
        print(f"❌ ERROR: Không thể replace text: {e}")
        return False
    
    # Success!
    print("\n" + "=" * 60)
    print("🎉 TẤT CẢ TESTS ĐỀU THÀNH CÔNG!")
    print("=" * 60)
    print("\n✅ Google APIs đã sẵn sàng sử dụng!")
    print("✅ Bạn có thể bắt đầu Phase 1: Backend Development")
    print("\n")
    
    return True

if __name__ == "__main__":
    success = test_connection()
    exit(0 if success else 1)

