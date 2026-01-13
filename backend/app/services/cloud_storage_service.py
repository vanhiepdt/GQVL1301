"""
Google Cloud Storage Service
Lưu và quản lý files hợp đồng trên Google Cloud Storage
"""

import os
from typing import Optional
from datetime import timedelta
from google.cloud import storage
from google.oauth2 import service_account
from app.core.config import settings


class CloudStorageService:
    """Service để upload/download files từ Google Cloud Storage"""
    
    def __init__(self):
        """Khởi tạo Cloud Storage client"""
        # Load credentials từ service account key
        self.credentials = service_account.Credentials.from_service_account_file(
            settings.GOOGLE_SERVICE_ACCOUNT_FILE,
            scopes=['https://www.googleapis.com/auth/cloud-platform']
        )

        # Khởi tạo Storage client
        self.client = storage.Client(
            credentials=self.credentials,
            project=settings.GOOGLE_CLOUD_PROJECT_ID
        )

        # Bucket name từ settings
        self.bucket_name = settings.GCS_BUCKET_NAME
        self.bucket = self.client.bucket(self.bucket_name)

        print(f"✅ CloudStorageService initialized")
        print(f"📦 Bucket: {self.bucket_name}")
    
    def upload_file(
        self,
        local_file_path: str,
        destination_blob_name: str,
        content_type: Optional[str] = None
    ) -> str:
        """
        Upload file lên Cloud Storage
        
        Args:
            local_file_path: Đường dẫn file local
            destination_blob_name: Tên file trên Cloud Storage (VD: "contracts/001-2024.pdf")
            content_type: MIME type (VD: "application/pdf")
            
        Returns:
            Public URL của file
        """
        try:
            # Tạo blob
            blob = self.bucket.blob(destination_blob_name)
            
            # Set content type nếu có
            if content_type:
                blob.content_type = content_type
            
            # Upload file
            blob.upload_from_filename(local_file_path)

            # Make file publicly accessible
            try:
                blob.make_public()
                print(f"✅ Uploaded and made public: {destination_blob_name}")
            except Exception as e:
                print(f"⚠️  Uploaded but couldn't make public: {e}")
                print(f"✅ Uploaded: {destination_blob_name}")
            
            # Return public URL
            return f"https://storage.googleapis.com/{self.bucket_name}/{destination_blob_name}"
            
        except Exception as e:
            raise Exception(f"Upload failed: {e}")
    
    def download_file(
        self,
        source_blob_name: str,
        destination_file_path: str
    ) -> str:
        """
        Download file từ Cloud Storage
        
        Args:
            source_blob_name: Tên file trên Cloud Storage
            destination_file_path: Đường dẫn lưu file local
            
        Returns:
            Đường dẫn file đã download
        """
        try:
            blob = self.bucket.blob(source_blob_name)

            # Tạo thư mục nếu chưa có
            dir_path = os.path.dirname(destination_file_path)
            if dir_path:  # Only create if directory path is not empty
                os.makedirs(dir_path, exist_ok=True)

            # Download file
            blob.download_to_filename(destination_file_path)

            print(f"✅ Downloaded: {source_blob_name}")
            return destination_file_path

        except Exception as e:
            raise Exception(f"Download failed: {e}")
    
    def delete_file(self, blob_name: str) -> bool:
        """
        Xóa file trên Cloud Storage
        
        Args:
            blob_name: Tên file cần xóa
            
        Returns:
            True nếu xóa thành công
        """
        try:
            blob = self.bucket.blob(blob_name)
            blob.delete()
            
            print(f"🗑️  Deleted: {blob_name}")
            return True
            
        except Exception as e:
            print(f"⚠️  Delete failed: {e}")
            return False
    
    def get_public_url(self, blob_name: str) -> str:
        """
        Lấy public URL của file
        
        Args:
            blob_name: Tên file
            
        Returns:
            Public URL
        """
        return f"https://storage.googleapis.com/{self.bucket_name}/{blob_name}"
    
    def file_exists(self, blob_name: str) -> bool:
        """
        Kiểm tra file có tồn tại không
        
        Args:
            blob_name: Tên file
            
        Returns:
            True nếu file tồn tại
        """
        blob = self.bucket.blob(blob_name)
        return blob.exists()
    
    def list_files(self, prefix: str = "") -> list:
        """
        Liệt kê files trong bucket

        Args:
            prefix: Prefix để filter (VD: "contracts/")

        Returns:
            List tên files
        """
        blobs = self.client.list_blobs(self.bucket_name, prefix=prefix)
        return [blob.name for blob in blobs]

    def get_signed_url(
        self,
        blob_name: str,
        expiration_minutes: int = 60
    ) -> str:
        """
        Tạo Signed URL (URL có thời hạn) cho file

        Args:
            blob_name: Tên file (VD: "contracts/001-2024.pdf")
            expiration_minutes: Thời hạn URL (phút), mặc định 60 phút

        Returns:
            Signed URL (có thời hạn)

        Note:
            - Signed URLs an toàn hơn Public URLs
            - URLs tự động hết hạn sau expiration_minutes
            - Không cần make bucket public
        """
        try:
            blob = self.bucket.blob(blob_name)

            # Generate signed URL
            url = blob.generate_signed_url(
                version="v4",
                expiration=timedelta(minutes=expiration_minutes),
                method="GET",
                credentials=self.credentials
            )

            return url

        except Exception as e:
            raise Exception(f"Generate signed URL failed: {e}")

