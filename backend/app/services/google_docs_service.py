"""
Google Docs Service - Tạo và quản lý hợp đồng trên Google Docs
"""

import os
import io
import sys
from typing import Dict, Optional
from datetime import datetime
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaIoBaseDownload
from docx import Document
from docx2pdf import convert
from app.core.config import settings
from app.services.cloud_storage_service import CloudStorageService

# Initialize COM for Windows
if sys.platform == 'win32':
    import pythoncom


class GoogleDocsService:
    """Service for Google Docs operations"""

    def __init__(self):
        """Initialize Google Docs and Drive services"""

        # Load credentials
        self.credentials = service_account.Credentials.from_service_account_file(
            settings.GOOGLE_APPLICATION_CREDENTIALS,
            scopes=settings.GOOGLE_SCOPES
        )

        # Build services
        self.docs_service = build('docs', 'v1', credentials=self.credentials)
        self.drive_service = build('drive', 'v3', credentials=self.credentials)

        # Template ID
        self.template_id = settings.GOOGLE_DOCS_TEMPLATE_ID

        # Storage folder (local temporary storage)
        self.storage_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'storage')

        # Cloud Storage service
        self.cloud_storage = CloudStorageService()

    def create_contract_document(
        self,
        title: str,
        replacements: Dict[str, str],
        contract_number: str,
        share_with_email: Optional[str] = None
    ) -> Dict[str, str]:
        """
        Tạo hợp đồng từ template và export ra PDF/DOCX, upload lên Cloud Storage

        Args:
            title: Tên document (VD: "Hợp đồng 001/2024/HĐ-TD")
            replacements: Dict placeholders và giá trị thay thế
            contract_number: Số hợp đồng (để đặt tên file)
            share_with_email: Email để share document (optional)

        Returns:
            {
                "document_id": "...",
                "document_url": "https://docs.google.com/document/d/.../edit",
                "pdf_url": "https://storage.googleapis.com/...",
                "docx_url": "https://storage.googleapis.com/...",
                "pdf_path": "contracts/001-2024-HD-TD.pdf",
                "docx_path": "contracts/001-2024-HD-TD.docx"
            }
        """
        try:
            print(f"📝 Creating contract document: {title}")

            # Step 1: Export template to DOCX
            print(f"� Exporting template to DOCX...")
            template_docx_path = self.export_to_docx_local(self.template_id, f"TEMPLATE_{contract_number}")
            print(f"✅ Template exported")

            # Step 2: Replace placeholders in DOCX file
            print(f"🔄 Replacing placeholders in DOCX...")
            local_docx_path = self._replace_placeholders_in_docx(
                template_docx_path,
                replacements,
                contract_number
            )
            print(f"✅ Placeholders replaced")

            # Step 3: Clean up template file
            if os.path.exists(template_docx_path):
                os.remove(template_docx_path)

            # Step 4: Convert DOCX to PDF (with replaced data)
            print(f"📄 Converting DOCX to PDF...")
            local_pdf_path = self._convert_docx_to_pdf(local_docx_path, contract_number)
            print(f"✅ PDF converted from DOCX")

            # Step 2: Upload to Cloud Storage
            print(f"☁️  Uploading to Cloud Storage...")

            # Generate cloud storage paths
            safe_filename = contract_number.replace('/', '-')
            cloud_pdf_path = f"contracts/{safe_filename}.pdf"
            cloud_docx_path = f"contracts/{safe_filename}.docx"

            # Upload PDF
            pdf_url = self.cloud_storage.upload_file(
                local_file_path=local_pdf_path,
                destination_blob_name=cloud_pdf_path,
                content_type="application/pdf"
            )

            # Upload DOCX
            docx_url = self.cloud_storage.upload_file(
                local_file_path=local_docx_path,
                destination_blob_name=cloud_docx_path,
                content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

            print(f"✅ Uploaded to Cloud Storage")
            print(f"📕 PDF URL: {pdf_url}")
            print(f"📘 DOCX URL: {docx_url}")

            # Step 5: Clean up local temporary files
            try:
                os.remove(local_pdf_path)
                os.remove(local_docx_path)
                print(f"🧹 Cleaned up local temporary files")
            except:
                pass

            return {
                "document_id": self.template_id,
                "document_url": f"https://docs.google.com/document/d/{self.template_id}/edit",
                "pdf_url": pdf_url,
                "docx_url": docx_url,
                "pdf_path": cloud_pdf_path,
                "docx_path": cloud_docx_path
            }

        except HttpError as error:
            raise Exception(f"Google API error: {error}")
        except Exception as e:
            raise Exception(f"Contract creation error: {e}")

    def _convert_docx_to_pdf(self, docx_path: str, contract_number: str) -> str:
        """
        Convert DOCX file to PDF

        Args:
            docx_path: Đường dẫn file DOCX
            contract_number: Số hợp đồng (để đặt tên file output)

        Returns:
            Đường dẫn file PDF
        """
        try:
            # Initialize COM for Windows
            if sys.platform == 'win32':
                pythoncom.CoInitialize()

            try:
                # Generate PDF path
                contracts_folder = os.path.join(self.storage_path, 'contracts')
                os.makedirs(contracts_folder, exist_ok=True)

                safe_filename = contract_number.replace('/', '-')
                pdf_path = os.path.join(contracts_folder, f"{safe_filename}.pdf")

                # Convert DOCX to PDF using docx2pdf (requires Microsoft Word)
                convert(docx_path, pdf_path)

                return pdf_path

            finally:
                # Uninitialize COM
                if sys.platform == 'win32':
                    pythoncom.CoUninitialize()

        except Exception as e:
            raise Exception(f"Failed to convert DOCX to PDF: {e}. Make sure Microsoft Word is installed.")


    def _replace_text_in_paragraph(self, paragraph, replacements: Dict[str, str]):
        """
        Replace placeholders trong một paragraph

        Xử lý toàn bộ paragraph text để tránh vấn đề placeholder bị chia thành nhiều runs

        Args:
            paragraph: Paragraph object từ python-docx
            replacements: Dict các placeholder và giá trị thay thế
        """
        # Lấy toàn bộ text của paragraph
        full_text = paragraph.text

        # Kiểm tra xem có placeholder nào trong text không
        has_placeholder = False
        for placeholder in replacements.keys():
            if placeholder in full_text:
                has_placeholder = True
                break

        if not has_placeholder:
            return

        # Replace tất cả placeholders trong full text
        new_text = full_text
        for placeholder, value in replacements.items():
            new_text = new_text.replace(placeholder, str(value))

        # Nếu text thay đổi, cập nhật paragraph
        if new_text != full_text:
            # Xóa tất cả runs hiện tại
            for run in paragraph.runs:
                run.text = ""

            # Thêm text mới vào run đầu tiên (hoặc tạo run mới nếu không có)
            if paragraph.runs:
                paragraph.runs[0].text = new_text
            else:
                paragraph.add_run(new_text)

    def _replace_placeholders_in_docx(
        self,
        template_path: str,
        replacements: Dict[str, str],
        contract_number: str
    ) -> str:
        """
        Replace placeholders trong file DOCX

        Args:
            template_path: Đường dẫn file DOCX template
            replacements: Dict placeholders và giá trị thay thế
            contract_number: Số hợp đồng (để đặt tên file output)

        Returns:
            Đường dẫn file DOCX đã replace placeholders
        """
        try:
            # Load DOCX file
            doc = Document(template_path)

            # Replace trong paragraphs
            for paragraph in doc.paragraphs:
                self._replace_text_in_paragraph(paragraph, replacements)

            # Replace trong tables
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        for paragraph in cell.paragraphs:
                            self._replace_text_in_paragraph(paragraph, replacements)

            # Save to new file
            contracts_folder = os.path.join(self.storage_path, 'contracts')
            os.makedirs(contracts_folder, exist_ok=True)

            safe_filename = contract_number.replace('/', '-')
            output_path = os.path.join(contracts_folder, f"{safe_filename}.docx")

            doc.save(output_path)

            return output_path

        except Exception as e:
            raise Exception(f"Failed to replace placeholders in DOCX: {e}")

    def _copy_template(self, title: str) -> str:
        """
        Copy template document để tạo document mới

        WORKAROUND: Vì Service Account bị giới hạn storage quota,
        chúng ta sẽ tạo document mới và copy content từ template

        Args:
            title: Tên document mới

        Returns:
            ID của document mới
        """
        try:
            # Step 1: Tạo document mới (trống)
            new_doc = self.docs_service.documents().create(
                body={'title': title}
            ).execute()

            new_doc_id = new_doc['documentId']

            # Step 2: Đọc content từ template
            template_doc = self.docs_service.documents().get(
                documentId=self.template_id
            ).execute()

            # Step 3: Copy content từ template sang document mới
            # Lấy toàn bộ text content
            template_content = template_doc.get('body', {}).get('content', [])

            # Build requests để insert content
            requests = []

            # Insert content từ template
            for element in template_content:
                if 'paragraph' in element:
                    paragraph = element['paragraph']
                    for text_element in paragraph.get('elements', []):
                        if 'textRun' in text_element:
                            text_content = text_element['textRun'].get('content', '')
                            if text_content.strip():  # Chỉ insert text không rỗng
                                requests.append({
                                    'insertText': {
                                        'location': {'index': 1},
                                        'text': text_content
                                    }
                                })

            # Execute batch insert
            if requests:
                # Reverse requests để insert theo đúng thứ tự
                requests.reverse()
                self.docs_service.documents().batchUpdate(
                    documentId=new_doc_id,
                    body={'requests': requests}
                ).execute()

            return new_doc_id

        except HttpError as error:
            raise Exception(f"Failed to copy template: {error}")

    def _delete_document(self, document_id: str):
        """
        Xóa document

        Args:
            document_id: ID của document cần xóa
        """
        try:
            self.drive_service.files().delete(fileId=document_id).execute()
        except HttpError:
            # Ignore errors when deleting
            pass

    def _replace_placeholders(self, document_id: str, replacements: Dict[str, str]):
        """
        Thay thế placeholders trong document

        Args:
            document_id: ID của document
            replacements: Dict placeholders và giá trị
        """
        requests = []

        for placeholder, value in replacements.items():
            requests.append({
                'replaceAllText': {
                    'containsText': {
                        'text': placeholder,
                        'matchCase': True
                    },
                    'replaceText': str(value)
                }
            })

        if requests:
            self.docs_service.documents().batchUpdate(
                documentId=document_id,
                body={'requests': requests}
            ).execute()

    def _make_public(self, document_id: str):
        """
        Make document publicly viewable (anyone with link can view)

        Args:
            document_id: ID của document
        """
        try:
            self.drive_service.permissions().create(
                fileId=document_id,
                body={
                    'type': 'anyone',
                    'role': 'reader'
                }
            ).execute()
        except HttpError:
            # Ignore if already public
            pass

    def _share_document(self, document_id: str, email: str, role: str = 'writer'):
        """
        Share document với user cụ thể

        Args:
            document_id: ID của document
            email: Email của user
            role: Quyền (reader, writer, commenter)
        """
        try:
            self.drive_service.permissions().create(
                fileId=document_id,
                body={
                    'type': 'user',
                    'role': role,
                    'emailAddress': email
                },
                sendNotificationEmail=True
            ).execute()
        except HttpError:
            # Ignore if already shared
            pass

    def _get_or_create_folder(self) -> str:
        """
        Lấy hoặc tạo folder lưu hợp đồng theo năm hiện tại

        Returns:
            Folder ID
        """
        current_year = datetime.now().year
        folder_name = f"Hợp đồng {current_year}"

        # Search for existing folder
        try:
            response = self.drive_service.files().list(
                q=f"name='{folder_name}' and mimeType='application/vnd.google-apps.folder' and trashed=false",
                spaces='drive',
                fields='files(id, name)'
            ).execute()

            folders = response.get('files', [])

            if folders:
                return folders[0]['id']

            # Create new folder
            folder_metadata = {
                'name': folder_name,
                'mimeType': 'application/vnd.google-apps.folder'
            }

            folder = self.drive_service.files().create(
                body=folder_metadata,
                fields='id'
            ).execute()

            # Make folder public
            self._make_public(folder['id'])

            return folder['id']

        except HttpError:
            # Return empty string if error (will save to root)
            return ''

    def export_to_docx_local(self, document_id: str, contract_number: str) -> str:
        """
        Export document sang Word (.docx) và lưu vào local storage

        Args:
            document_id: ID của document
            contract_number: Số hợp đồng (VD: "001/2024/HĐ-TD")

        Returns:
            Đường dẫn file local (absolute path)
        """
        try:
            # Create contracts folder if not exists
            contracts_folder = os.path.join(self.storage_path, 'contracts')
            os.makedirs(contracts_folder, exist_ok=True)

            # Generate filename
            safe_filename = contract_number.replace('/', '-')
            filename = f"{safe_filename}.docx"
            file_path = os.path.join(contracts_folder, filename)

            # Export from Google Docs
            request = self.drive_service.files().export_media(
                fileId=document_id,
                mimeType='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
            )

            # Save to file
            with open(file_path, 'wb') as f:
                f.write(request.execute())

            # Return absolute path
            return file_path

        except HttpError as error:
            raise Exception(f"Export DOCX error: {error}")

    def export_to_pdf_local(self, document_id: str, contract_number: str) -> str:
        """
        Export document sang PDF và lưu vào local storage

        Args:
            document_id: ID của document
            contract_number: Số hợp đồng (VD: "001/2024/HĐ-TD")

        Returns:
            Đường dẫn file local (absolute path)
        """
        try:
            # Create contracts folder if not exists
            contracts_folder = os.path.join(self.storage_path, 'contracts')
            os.makedirs(contracts_folder, exist_ok=True)

            # Generate filename
            safe_filename = contract_number.replace('/', '-')
            filename = f"{safe_filename}.pdf"
            file_path = os.path.join(contracts_folder, filename)

            # Export from Google Docs
            request = self.drive_service.files().export_media(
                fileId=document_id,
                mimeType='application/pdf'
            )

            # Save to file
            with open(file_path, 'wb') as f:
                f.write(request.execute())

            # Return absolute path
            return file_path

        except HttpError as error:
            raise Exception(f"Export PDF error: {error}")

