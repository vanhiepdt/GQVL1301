"""
Script để make bucket public - cho phép download files công khai
"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from google.cloud import storage
from google.oauth2 import service_account
from app.core.config import settings


def make_bucket_public():
    """Make bucket public để cho phép download files"""
    
    print("=" * 70)
    print("🔓 MAKING BUCKET PUBLIC")
    print("=" * 70)
    print()
    
    try:
        # Initialize Cloud Storage client
        print("📝 Initializing Cloud Storage client...")
        credentials = service_account.Credentials.from_service_account_file(
            settings.GOOGLE_SERVICE_ACCOUNT_FILE,
            scopes=['https://www.googleapis.com/auth/cloud-platform']
        )
        
        client = storage.Client(
            credentials=credentials,
            project=settings.GOOGLE_CLOUD_PROJECT_ID
        )
        
        bucket_name = settings.GCS_BUCKET_NAME
        bucket = client.bucket(bucket_name)
        
        print(f"📦 Bucket: {bucket_name}")
        print()
        
        # Make bucket public
        print("🔓 Setting bucket to public...")
        
        policy = bucket.get_iam_policy(requested_policy_version=3)
        policy.bindings.append({
            "role": "roles/storage.objectViewer",
            "members": {"allUsers"}
        })
        
        bucket.set_iam_policy(policy)
        
        print("✅ Bucket is now public!")
        print()
        
        print("=" * 70)
        print("🎉 SUCCESS!")
        print("=" * 70)
        print()
        
        print("💡 NOW YOU CAN:")
        print("1. Upload files to bucket")
        print("2. Access files via public URLs")
        print("3. Download files from anywhere")
        print()
        
        print("🔗 PUBLIC URL FORMAT:")
        print(f"   https://storage.googleapis.com/{bucket_name}/contracts/FILENAME.pdf")
        print()
        
        print("⚠️  SECURITY NOTE:")
        print("   - Anyone with the URL can download files")
        print("   - URLs are not guessable (long random names)")
        print("   - For better security, use Signed URLs instead")
        print()
        
    except Exception as e:
        print()
        print("=" * 70)
        print("❌ ERROR")
        print("=" * 70)
        print(f"Error: {e}")
        print()
        
        import traceback
        print("Traceback:")
        traceback.print_exc()
        print()
        
        print("💡 POSSIBLE ISSUES:")
        print("1. Service Account doesn't have 'Storage Admin' role")
        print("2. Bucket doesn't exist")
        print("3. Project ID is incorrect")
        print()
        
        print("🔧 TO FIX:")
        print("1. Go to: https://console.cloud.google.com/iam-admin/iam")
        print("2. Find your Service Account")
        print("3. Click 'Edit' (pencil icon)")
        print("4. Add role: 'Storage Admin'")
        print("5. Save and try again")
        print()


if __name__ == "__main__":
    make_bucket_public()

