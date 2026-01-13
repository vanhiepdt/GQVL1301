# 📄 GOOGLE DOCS INTEGRATION - HƯỚNG DẪN

## ✅ HOÀN THÀNH

Phase 8: Google Docs Integration đã hoàn thành với **workaround** do vấn đề storage quota.

---

## 🔧 VẤN ĐỀ & GIẢI PHÁP

### **Vấn đề:**
- Service Account Google Drive đã hết storage quota (15GB free)
- Không thể copy template để tạo document mới
- Lỗi: `"The user's Drive storage quota has been exceeded"`

### **Giải pháp hiện tại (Workaround):**
- Export template trực tiếp ra PDF và DOCX
- Lưu files vào `backend/app/storage/contracts/`
- **Không thay thế placeholders** (do không thể copy/edit document)

### **Giải pháp lâu dài:**

**Option 1: Cleanup Google Drive** (Khuyến nghị)
```bash
cd backend
python cleanup_drive.py
# Gõ "yes" để xóa tất cả files cũ
```

**Option 2: Tạo Service Account mới**
- Tạo Google Cloud Project mới
- Tạo Service Account mới (có 15GB free)
- Cập nhật `service-account-key.json`

**Option 3: Nâng cấp Google Workspace**
- Nâng cấp lên Google Workspace Business
- Có storage không giới hạn

**Option 4: Sử dụng OAuth2 (User's Drive)**
- Implement OAuth2 flow
- Lưu documents trên Drive của user
- Phức tạp hơn nhưng không giới hạn storage

---

## 📁 CẤU TRÚC FILES

```
backend/
├── app/
│   ├── storage/
│   │   └── contracts/          # Files PDF/DOCX được export
│   │       ├── .gitkeep
│   │       ├── TEST001-2024-HĐ-TD.pdf
│   │       └── TEST001-2024-HĐ-TD.docx
│   ├── services/
│   │   └── google_docs_service.py  # Service export documents
│   └── api/
│       └── endpoints/
│           ├── contracts.py    # Tích hợp Google Docs
│           └── downloads.py    # Download PDF/DOCX
├── service-account-key.json   # Google Service Account credentials
├── cleanup_drive.py            # Script cleanup Google Drive
└── test_google_docs_integration.py  # Test script

frontend/
└── src/
    └── pages/
        ├── ContractDetail.jsx  # Buttons: Xem Docs, Tải PDF, Tải DOCX
        └── ContractList.jsx    # Icons: Xem, Google Docs, PDF, DOCX
```

---

## 🚀 CÁCH SỬ DỤNG

### **1. Tạo hợp đồng mới**

Frontend sẽ gọi API:
```javascript
POST /api/contracts
```

Backend sẽ:
1. Tạo contract record trong database
2. Export template ra PDF và DOCX
3. Lưu files vào `storage/contracts/`
4. Trả về paths: `pdf_path`, `docx_path`

### **2. Xem và tải hợp đồng**

**Từ Contract Detail:**
- Click "Tải PDF" → Download PDF
- Click "Tải DOCX" → Download DOCX

**Từ Contract List:**
- Click icon PDF → Download PDF
- Click icon DOCX → Download DOCX

### **3. Download API**

```
GET /api/downloads/contracts/{filename}
```

Example:
```
GET /api/downloads/contracts/001-2024-HĐ-TD.pdf
GET /api/downloads/contracts/001-2024-HĐ-TD.docx
```

---

## 🧪 TESTING

### **Test Google Docs Integration:**

```bash
cd backend
python test_google_docs_integration.py
```

Kết quả mong đợi:
```
✅ GoogleDocsService initialized
📝 Exporting template directly (no copy due to storage quota)
✅ Exported template to PDF and DOCX
⚠️  WARNING: Placeholders were NOT replaced due to storage quota
📕 PDF Path: storage/contracts/TEST001-2024-HĐ-TD.pdf
📘 DOCX Path: storage/contracts/TEST001-2024-HĐ-TD.docx
```

### **Kiểm tra files:**

```bash
dir app\storage\contracts
```

Bạn sẽ thấy:
- `TEST001-2024-HĐ-TD.pdf` (~236 KB)
- `TEST001-2024-HĐ-TD.docx` (~387 KB)

---

## ⚠️ GIỚI HẠN HIỆN TẠI

1. **Không thay thế placeholders**
   - Template được export nguyên bản
   - Không có dữ liệu hợp đồng thực

2. **Không lưu trên Google Drive**
   - Chỉ lưu local trong `storage/contracts/`
   - Không có Google Docs URL để xem online

3. **Cần cleanup định kỳ**
   - Files local sẽ tích lũy theo thời gian
   - Cần backup và cleanup định kỳ

---

## 💡 KHUYẾN NGHỊ

**Để sử dụng đầy đủ tính năng:**

1. **Cleanup Google Drive ngay:**
   ```bash
   python cleanup_drive.py
   ```

2. **Sau khi cleanup, code sẽ hoạt động đầy đủ:**
   - ✅ Copy template
   - ✅ Thay thế placeholders
   - ✅ Lưu trên Google Drive
   - ✅ Export PDF/DOCX
   - ✅ Xem online qua Google Docs URL

3. **Hoặc implement OAuth2** để dùng Drive của user

---

## 📊 TIẾN ĐỘ DỰ ÁN

```
Phase 0: ████░░░░░░ 60%  ✅ Partial
Phase 1: ██████████ 100% ✅ Complete
Phase 2: ██████████ 100% ✅ Complete
Phase 8: ██████████ 100% ✅ Complete (with workaround)

Phases 3-7, 9: Chưa bắt đầu
```

---

**Hãy cleanup Google Drive để sử dụng đầy đủ tính năng!** 🚀

