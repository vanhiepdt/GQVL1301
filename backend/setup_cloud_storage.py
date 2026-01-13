"""
Interactive setup script for Google Cloud Storage
"""

import os
import sys


def setup_cloud_storage():
    """Interactive setup wizard"""
    
    print("=" * 70)
    print("🔧 GOOGLE CLOUD STORAGE - SETUP WIZARD")
    print("=" * 70)
    print()
    
    print("📖 Hướng dẫn này sẽ giúp bạn cấu hình Google Cloud Storage")
    print()
    
    # Step 1: Project ID
    print("📋 BƯỚC 1: LẤY PROJECT ID")
    print("-" * 70)
    print("1. Mở Google Cloud Console: https://console.cloud.google.com")
    print("2. Click vào Project selector (góc trên bên trái)")
    print("3. Copy PROJECT ID (không phải Project Name)")
    print()
    print("Ví dụ:")
    print("  ❌ Project Name: 'My Project'")
    print("  ✅ Project ID: 'my-project-123456'")
    print()
    
    project_id = input("Nhập PROJECT ID của bạn: ").strip()
    
    if not project_id:
        print("❌ Project ID không được để trống!")
        return
    
    print(f"✅ Project ID: {project_id}")
    print()
    
    # Step 2: Bucket Name
    print("📋 BƯỚC 2: TẠO BUCKET")
    print("-" * 70)
    print("1. Vào: https://console.cloud.google.com/storage")
    print("2. Click 'Create bucket'")
    print("3. Đặt tên bucket (chỉ dùng chữ thường, số, dấu gạch ngang)")
    print("4. Location type: Region")
    print("5. Location: asia-southeast1 (Singapore)")
    print("6. Storage class: Standard")
    print("7. Access control: Uniform")
    print("8. Click 'Create'")
    print()
    
    bucket_name = input("Nhập tên bucket (mặc định: gqvl-contracts): ").strip()
    
    if not bucket_name:
        bucket_name = "gqvl-contracts"
    
    print(f"✅ Bucket name: {bucket_name}")
    print()
    
    # Step 3: Service Account
    print("📋 BƯỚC 3: CẤP QUYỀN CHO SERVICE ACCOUNT")
    print("-" * 70)
    
    # Try to read service account email
    sa_email = None
    if os.path.exists("service-account-key.json"):
        try:
            import json
            with open("service-account-key.json", "r") as f:
                data = json.load(f)
                sa_email = data.get("client_email")
        except:
            pass
    
    if sa_email:
        print(f"✅ Service Account email: {sa_email}")
        print()
        print("Làm theo các bước sau:")
        print(f"1. Vào bucket '{bucket_name}' trong Cloud Storage")
        print("2. Click tab 'Permissions'")
        print("3. Click 'Grant Access'")
        print(f"4. New principals: {sa_email}")
        print("5. Role: Storage Object Admin")
        print("6. Click 'Save'")
    else:
        print("⚠️  Không tìm thấy service-account-key.json")
        print("Vui lòng đảm bảo file này tồn tại trong thư mục backend/")
    
    print()
    input("Nhấn Enter sau khi đã cấp quyền...")
    print()
    
    # Step 4: Update .env
    print("📋 BƯỚC 4: CẬP NHẬT .ENV")
    print("-" * 70)
    
    env_content = f"""
# Google Cloud Storage Configuration
GOOGLE_CLOUD_PROJECT_ID={project_id}
GCS_BUCKET_NAME={bucket_name}
GOOGLE_SERVICE_ACCOUNT_FILE=service-account-key.json
"""
    
    print("Thêm các dòng sau vào file .env:")
    print(env_content)
    
    # Ask if want to auto-update
    auto_update = input("Tự động thêm vào .env? (y/n): ").strip().lower()
    
    if auto_update == 'y':
        try:
            with open(".env", "a", encoding="utf-8") as f:
                f.write(env_content)
            print("✅ Đã cập nhật .env")
        except Exception as e:
            print(f"❌ Lỗi: {e}")
            print("Vui lòng thêm thủ công vào .env")
    else:
        print("💡 Vui lòng thêm thủ công vào .env")
    
    print()
    
    # Step 5: Test
    print("📋 BƯỚC 5: TEST KẾT NỐI")
    print("-" * 70)
    print("Chạy lệnh sau để test:")
    print()
    print("  python test_cloud_storage.py")
    print()
    
    test_now = input("Chạy test ngay bây giờ? (y/n): ").strip().lower()
    
    if test_now == 'y':
        print()
        print("=" * 70)
        os.system("python test_cloud_storage.py")
    else:
        print()
        print("💡 Hãy chạy test sau khi hoàn tất setup")
    
    print()
    print("=" * 70)
    print("🎉 SETUP HOÀN TẤT!")
    print("=" * 70)
    print()
    print("📖 Xem thêm hướng dẫn chi tiết tại:")
    print("   GOOGLE_CLOUD_STORAGE_SETUP.md")
    print()


if __name__ == "__main__":
    try:
        setup_cloud_storage()
    except KeyboardInterrupt:
        print("\n\n❌ Đã hủy setup")
        sys.exit(1)

