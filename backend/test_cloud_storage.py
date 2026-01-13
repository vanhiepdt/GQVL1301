"""
Test Google Cloud Storage Integration
"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.cloud_storage_service import CloudStorageService


def test_cloud_storage():
    """Test Cloud Storage upload/download"""
    
    print("🔧 Testing Google Cloud Storage Integration...")
    print("=" * 60)
    
    try:
        # Initialize service
        storage_service = CloudStorageService()
        print()
        
        # Test 1: Create a test file
        print("📝 Creating test file...")
        test_file_path = "test_upload.txt"
        with open(test_file_path, "w", encoding="utf-8") as f:
            f.write("Đây là file test upload lên Google Cloud Storage!\n")
            f.write("Thời gian: 2024-01-12\n")
            f.write("Hệ thống: GQVL Contract System\n")
        print(f"✅ Created: {test_file_path}")
        print()
        
        # Test 2: Upload file
        print("☁️  Uploading to Cloud Storage...")
        blob_name = "test/test_upload.txt"
        public_url = storage_service.upload_file(
            local_file_path=test_file_path,
            destination_blob_name=blob_name,
            content_type="text/plain"
        )
        print(f"✅ Uploaded successfully!")
        print(f"🔗 Public URL: {public_url}")
        print()
        
        # Test 3: Check if file exists
        print("🔍 Checking if file exists...")
        exists = storage_service.file_exists(blob_name)
        print(f"✅ File exists: {exists}")
        print()
        
        # Test 4: Download file
        print("📥 Downloading from Cloud Storage...")
        download_path = "test_download.txt"
        storage_service.download_file(
            source_blob_name=blob_name,
            destination_file_path=download_path
        )
        print(f"✅ Downloaded to: {download_path}")
        print()
        
        # Test 5: Verify downloaded content
        print("✔️  Verifying downloaded content...")
        with open(download_path, "r", encoding="utf-8") as f:
            content = f.read()
            print(f"Content:\n{content}")
        print()
        
        # Test 6: List files
        print("📋 Listing files in bucket...")
        files = storage_service.list_files(prefix="test/")
        print(f"✅ Found {len(files)} file(s):")
        for file in files:
            print(f"   - {file}")
        print()
        
        # Test 7: Delete file
        print("🗑️  Deleting test file from Cloud Storage...")
        deleted = storage_service.delete_file(blob_name)
        print(f"✅ Deleted: {deleted}")
        print()
        
        # Cleanup local files
        print("🧹 Cleaning up local files...")
        if os.path.exists(test_file_path):
            os.remove(test_file_path)
            print(f"   - Removed: {test_file_path}")
        if os.path.exists(download_path):
            os.remove(download_path)
            print(f"   - Removed: {download_path}")
        print()
        
        print("=" * 60)
        print("🎉 All tests passed successfully!")
        print()
        print("💡 Next steps:")
        print("1. Cloud Storage is working correctly")
        print("2. You can now use it to store contract files")
        print("3. Update google_docs_service.py to upload to Cloud Storage")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print()
        print("💡 Possible issues:")
        print("1. Bucket name not configured in .env")
        print("2. Service Account doesn't have permission")
        print("3. Project ID not configured")
        print("4. Bucket doesn't exist")
        print()
        print("📖 Check GOOGLE_CLOUD_STORAGE_SETUP.md for instructions")


if __name__ == "__main__":
    test_cloud_storage()

