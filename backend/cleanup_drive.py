"""
Script để xem và xóa files trong Google Drive của Service Account
"""

import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from dotenv import load_dotenv

load_dotenv()

SERVICE_ACCOUNT_FILE = 'service-account-key.json'
SCOPES = ['https://www.googleapis.com/auth/drive']

def cleanup_drive():
    print("=" * 60)
    print("🗑️  CLEANUP GOOGLE DRIVE - SERVICE ACCOUNT")
    print("=" * 60)
    
    # Load credentials
    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES
    )
    
    drive_service = build('drive', 'v3', credentials=credentials)
    
    # List all files
    print("\n📁 Danh sách files trong Drive của Service Account:\n")
    
    results = drive_service.files().list(
        pageSize=100,
        fields="files(id, name, mimeType, size, createdTime)"
    ).execute()
    
    files = results.get('files', [])
    
    if not files:
        print("✅ Drive trống! Không có file nào.")
        return
    
    total_size = 0
    for i, file in enumerate(files, 1):
        size = int(file.get('size', 0))
        total_size += size
        size_mb = size / (1024 * 1024)
        
        print(f"{i}. {file['name']}")
        print(f"   ID: {file['id']}")
        print(f"   Type: {file['mimeType']}")
        print(f"   Size: {size_mb:.2f} MB")
        print(f"   Created: {file['createdTime']}")
        print()
    
    print(f"📊 Tổng dung lượng: {total_size / (1024 * 1024):.2f} MB")
    print(f"📊 Số lượng files: {len(files)}")
    
    # Ask to delete
    print("\n" + "=" * 60)
    choice = input("Bạn có muốn XÓA TẤT CẢ files này không? (yes/no): ")
    
    if choice.lower() == 'yes':
        print("\n🗑️  Đang xóa files...")
        for file in files:
            try:
                drive_service.files().delete(fileId=file['id']).execute()
                print(f"✅ Đã xóa: {file['name']}")
            except Exception as e:
                print(f"❌ Lỗi khi xóa {file['name']}: {e}")
        
        print("\n🎉 Hoàn thành! Drive đã được dọn dẹp.")
    else:
        print("\n❌ Hủy bỏ. Không xóa file nào.")

if __name__ == "__main__":
    cleanup_drive()

