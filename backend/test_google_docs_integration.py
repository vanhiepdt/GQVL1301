"""
Test Google Docs Integration
"""

from app.services.google_docs_service import GoogleDocsService
from datetime import datetime

def test_google_docs():
    """Test creating a contract document"""
    
    print("🔧 Testing Google Docs Integration...")
    print("=" * 60)
    
    try:
        # Initialize service
        service = GoogleDocsService()
        print("✅ GoogleDocsService initialized")
        
        # Test data
        replacements = {
            "{{sohopdong}}": "TEST001",
            "{{namhopdong}}": "2024",
            "{{ngayhopdong}}": datetime.now().strftime("%d"),
            "{{thanghopdong}}": datetime.now().strftime("%m"),
            "{{hovaten}}": "Nguyễn Văn Test",
            "{{ngaysinh}}": "01/01/1990",
            "{{gioitinh}}": "Nam",
            "{{cmnd}}": "001234567890",
            "{{ngaycap}}": "01/01/2020",
            "{{noicap}}": "Cục Cảnh sát ĐKQL cư trú và DLQG về dân cư",
            "{{dienthoai}}": "0123456789",
            "{{diachi}}": "Thôn Test, Xã Test, Tỉnh Test",
            "{{tinh}}": "Tỉnh Test",
            "{{xa}}": "Xã Test",
            "{{thon}}": "Thôn Test",
            "{{sotien}}": "50,000,000",
            "{{sotienbangchu}}": "Năm mươi triệu đồng chẵn",
            "{{kyhan}}": "12",
            "{{laisuat}}": "7.9248",
            "{{ngaygiaingan}}": "15/01/2024",
            "{{mucdich}}": "Sản xuất nông nghiệp",
            "{{laihangthang}}": "330,100",
        }
        
        print("\n📝 Creating test contract document...")
        result = service.create_contract_document(
            title="Hợp đồng TEST001/2024/HĐ-TD",
            replacements=replacements,
            contract_number="TEST001/2024/HĐ-TD",
            share_with_email=None
        )
        
        print("\n✅ Document created successfully!")
        print(f"📄 Document ID: {result['document_id']}")
        print(f"🔗 Document URL: {result['document_url']}")
        print(f"📕 PDF Path: {result.get('pdf_path', 'N/A')}")
        print(f"📘 DOCX Path: {result.get('docx_path', 'N/A')}")
        
        print("\n" + "=" * 60)
        print("🎉 Test completed successfully!")
        print("\n💡 Next steps:")
        print("1. Open the Google Docs URL to verify the document")
        print("2. Check the storage/contracts folder for PDF and DOCX files")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Possible issues:")
        print("1. Service account credentials not found or invalid")
        print("2. Template ID not found or not accessible")
        print("3. Google Drive storage quota exceeded")
        print("4. Network connection issues")

if __name__ == "__main__":
    test_google_docs()

