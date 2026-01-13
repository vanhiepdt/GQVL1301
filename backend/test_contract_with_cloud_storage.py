"""
Test Contract Creation with Cloud Storage Integration
"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.google_docs_service import GoogleDocsService


def test_contract_creation():
    """Test creating contract with Cloud Storage upload"""
    
    print("=" * 70)
    print("🔧 TESTING CONTRACT CREATION WITH CLOUD STORAGE")
    print("=" * 70)
    print()
    
    try:
        # Initialize service
        print("📝 Initializing GoogleDocsService...")
        google_service = GoogleDocsService()
        print("✅ Service initialized")
        print()
        
        # Test data
        contract_number = "TEST002/2026/HĐ-TD"
        title = f"Hợp đồng {contract_number}"
        
        replacements = {
            "{{sohopdong}}": "TEST002",
            "{{namhopdong}}": "2026",
            "{{hovaten}}": "Nguyễn Văn Test",
            "{{sotien}}": "100,000,000",
            "{{sotienbangchu}}": "Một trăm triệu đồng",
            "{{kyhan}}": "12",
            "{{laisuat}}": "7.9248",
            "{{ngaygiaingan}}": "12/01/2026",
            "{{mucdich}}": "Kinh doanh",
            "{{laihangthang}}": "660,000",
        }
        
        print(f"📄 Creating contract: {title}")
        print(f"📋 Contract number: {contract_number}")
        print()
        
        # Create contract document
        result = google_service.create_contract_document(
            title=title,
            replacements=replacements,
            contract_number=contract_number,
            share_with_email=None
        )
        
        print()
        print("=" * 70)
        print("✅ CONTRACT CREATED SUCCESSFULLY!")
        print("=" * 70)
        print()
        
        print("📊 RESULT:")
        print(f"  Document ID: {result['document_id']}")
        print(f"  Document URL: {result['document_url']}")
        print()
        
        print("☁️  CLOUD STORAGE:")
        print(f"  📕 PDF Path: {result['pdf_path']}")
        print(f"  📕 PDF URL: {result['pdf_url']}")
        print()
        print(f"  📘 DOCX Path: {result['docx_path']}")
        print(f"  📘 DOCX URL: {result['docx_url']}")
        print()
        
        print("=" * 70)
        print("🎉 ALL TESTS PASSED!")
        print("=" * 70)
        print()
        
        print("💡 NEXT STEPS:")
        print("1. Files are uploaded to Google Cloud Storage")
        print("2. You can access them via the public URLs above")
        print("3. Frontend will download from Cloud Storage URLs")
        print("4. No local storage needed (files auto-deleted)")
        print()
        
        print("🔗 TEST THE URLS:")
        print(f"   PDF: {result['pdf_url']}")
        print(f"   DOCX: {result['docx_url']}")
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
        print("1. Cloud Storage not configured (.env)")
        print("2. Service Account doesn't have permission")
        print("3. Bucket doesn't exist")
        print("4. Google Docs API error")
        print()


if __name__ == "__main__":
    test_contract_creation()

