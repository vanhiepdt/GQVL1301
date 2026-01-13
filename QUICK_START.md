# 🚀 QUICK START - BẮT ĐẦU NGAY!

## 📋 NHỮNG GÌ BẠN CẦN LÀM NGAY BÂY GIỜ

### ✅ Đã hoàn thành (bởi developer):
- ✅ Tạo cấu trúc thư mục dự án
- ✅ Tạo file cấu hình
- ✅ Tạo script test connection
- ✅ Viết hướng dẫn chi tiết

### ⏳ BẠN CẦN LÀM (khoảng 30-45 phút):

---

## 🎯 BƯỚC 1: MỞ HƯỚNG DẪN CHI TIẾT

Mở file này và làm theo từng bước:

```
📁 docs/GOOGLE_CLOUD_SETUP.md
```

Hoặc mở checklist để đánh dấu tiến độ:

```
📁 docs/PHASE_0_CHECKLIST.md
```

---

## 🎯 BƯỚC 2: TÓM TẮT NHANH

### 2.1. Tạo Google Cloud Project (5 phút)
1. Vào: https://console.cloud.google.com/
2. Tạo project: "GQVL-Contract-System"
3. Enable 2 APIs:
   - Google Docs API
   - Google Drive API

### 2.2. Tạo Service Account (5 phút)
1. Vào: IAM & Admin → Service Accounts
2. Tạo: `gqvl-backend-service`
3. Gán quyền: Editor
4. Tạo Key (JSON)
5. Download về

### 2.3. Di chuyển file credentials (1 phút)
```powershell
# Thay đổi đường dẫn Downloads nếu cần
Move-Item "C:\Users\YourName\Downloads\gqvl-contract-system-*.json" "D:\GQVL\backend\service-account-key.json"
```

### 2.4. Tạo Template Google Docs (10 phút)
1. Upload `Hop dong tin dung.docx` lên Google Drive
2. Mở bằng Google Docs
3. Find & Replace:
   - `[[` → `{{`
   - `]]` → `}}`
4. Đổi tên: "GQVL Contract Template"
5. Copy Template ID từ URL
6. Share với Service Account email (quyền Editor)

### 2.5. Cấu hình Backend (5 phút)
```powershell
# Copy .env.example
Copy-Item backend\.env.example backend\.env

# Mở file .env và điền:
# - GOOGLE_DOCS_TEMPLATE_ID (từ bước 2.4)
# - SECRET_KEY (tạo random)
```

Tạo SECRET_KEY:
```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 2.6. Cài đặt Python packages (5-10 phút)
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2.7. Test Connection (1 phút)
```powershell
python test_google_api.py
```

Nếu thấy:
```
🎉 TẤT CẢ TESTS ĐỀU THÀNH CÔNG!
```

→ **HOÀN THÀNH! 🎉**

---

## 📝 THÔNG TIN CẦN LƯU

Sau khi hoàn thành, ghi lại 3 thông tin này:

```
1. Project ID: _______________________________

2. Service Account Email: 
   _______________________________@_______________.iam.gserviceaccount.com

3. Template ID: 
   _______________________________
```

---

## ❓ GẶP VẤN ĐỀ?

### Lỗi thường gặp:

**1. "python không được nhận dạng"**
→ Cài Python 3.10+: https://www.python.org/downloads/

**2. "File service-account-key.json không tồn tại"**
→ Kiểm tra lại đường dẫn khi di chuyển file

**3. "Template không tồn tại hoặc chưa được share"**
→ Đảm bảo đã share template với Service Account email

**4. "Service Account không có quyền"**
→ Kiểm tra quyền share phải là "Editor"

---

## ⏭️ SAU KHI HOÀN THÀNH

Báo lại cho developer với 3 thông tin đã lưu ở trên để bắt đầu **Phase 1: Backend Development**!

---

## 🚀 KHỞI ĐỘNG ỨNG DỤNG

### Cách 1: Khởi động tất cả (Khuyến nghị)
```powershell
# Double-click file này hoặc chạy:
start-all.bat
```

Sẽ mở 2 cửa sổ terminal:
- **Backend**: http://localhost:8000
- **Frontend**: http://localhost:3000

### Cách 2: Khởi động riêng lẻ

**Chỉ Backend:**
```powershell
start-backend.bat
```

**Chỉ Frontend:**
```powershell
start-frontend.bat
```

### Cách 3: Khởi động thủ công

**Backend:**
```powershell
cd backend
.venv\Scripts\activate
uvicorn app.main:app --reload
```

**Frontend:**
```powershell
cd frontend
npm run dev
```

---

## 📚 TÀI LIỆU CHI TIẾT

- [Hướng dẫn đầy đủ](docs/GOOGLE_CLOUD_SETUP.md)
- [Checklist theo dõi](docs/PHASE_0_CHECKLIST.md)
- [README tổng quan](README.md)

