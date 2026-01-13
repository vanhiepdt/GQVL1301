# ✅ PHASE 0 CHECKLIST - SETUP GOOGLE CLOUD

Đánh dấu ✅ vào mỗi bước khi hoàn thành.

---

## 🌐 BƯỚC 1: TẠO GOOGLE CLOUD PROJECT

- [ ] Truy cập https://console.cloud.google.com/
- [ ] Đăng nhập bằng Gmail
- [ ] Tạo project mới: "GQVL-Contract-System"
- [ ] Ghi lại Project ID: `_______________________________`

---

## 🔌 BƯỚC 2: ENABLE APIS

- [ ] Enable Google Docs API
- [ ] Enable Google Drive API
- [ ] Verify: Vào "APIs & Services" → "Enabled APIs & services"
  - [ ] Thấy Google Docs API
  - [ ] Thấy Google Drive API

---

## 🔑 BƯỚC 3: TẠO SERVICE ACCOUNT

- [ ] Vào "IAM & Admin" → "Service Accounts"
- [ ] Tạo Service Account: `gqvl-backend-service`
- [ ] Gán quyền: Editor
- [ ] Ghi lại Service Account Email:
  ```
  _______________________________@_______________.iam.gserviceaccount.com
  ```

---

## 📥 BƯỚC 4: TẢI CREDENTIALS

- [ ] Tạo Key (JSON) cho Service Account
- [ ] Download file JSON về máy
- [ ] Di chuyển file vào `D:\GQVL\backend\service-account-key.json`
- [ ] Verify: File tồn tại tại đúng vị trí

---

## 📄 BƯỚC 5: TẠO TEMPLATE GOOGLE DOCS

- [ ] Upload file `Hop dong tin dung.docx` lên Google Drive
- [ ] Convert sang Google Docs
- [ ] Thay thế placeholders:
  - [ ] `[[` → `{{`
  - [ ] `]]` → `}}`
- [ ] Đổi tên file: "GQVL Contract Template"
- [ ] Lấy Template ID từ URL
- [ ] Ghi lại Template ID:
  ```
  _______________________________
  ```
- [ ] Share template với Service Account Email (quyền Editor)
- [ ] BỎ TICK "Notify people"

---

## ⚙️ BƯỚC 6: CẤU HÌNH BACKEND

- [ ] Copy file `.env.example` thành `.env`:
  ```powershell
  Copy-Item backend\.env.example backend\.env
  ```
- [ ] Mở file `backend\.env`
- [ ] Điền `GOOGLE_DOCS_TEMPLATE_ID` (từ Bước 5)
- [ ] Tạo SECRET_KEY (random string):
  ```powershell
  python -c "import secrets; print(secrets.token_urlsafe(32))"
  ```
- [ ] Điền SECRET_KEY vào `.env`

---

## 🐍 BƯỚC 7: CÀI ĐẶT PYTHON DEPENDENCIES

- [ ] Mở PowerShell tại thư mục `D:\GQVL\backend`
- [ ] Tạo virtual environment:
  ```powershell
  python -m venv venv
  ```
- [ ] Activate virtual environment:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- [ ] Cài đặt dependencies:
  ```powershell
  pip install -r requirements.txt
  ```
- [ ] Verify: Không có lỗi trong quá trình cài đặt

---

## 🧪 BƯỚC 8: TEST CONNECTION

- [ ] Chạy test script:
  ```powershell
  python test_google_api.py
  ```
- [ ] Verify tất cả tests pass:
  - [ ] ✅ Service account file tồn tại
  - [ ] ✅ Credentials loaded
  - [ ] ✅ API clients built
  - [ ] ✅ Template ID valid
  - [ ] ✅ Template access successful
  - [ ] ✅ Copy template successful
  - [ ] ✅ Text replacement successful

---

## 🎉 HOÀN THÀNH!

Nếu tất cả các bước trên đều ✅, bạn đã hoàn thành Phase 0!

### 📝 Thông tin cần lưu:

```
Project ID: _______________________________
Service Account Email: _______________________________
Template ID: _______________________________
```

### ⏭️ Bước tiếp theo:

Báo lại cho developer để bắt đầu **Phase 1: Backend Development**!

---

## ❓ TROUBLESHOOTING

### Lỗi: "File service-account-key.json không tồn tại"
→ Kiểm tra lại Bước 4, đảm bảo file đã được di chuyển đúng vị trí

### Lỗi: "Template không tồn tại hoặc chưa được share"
→ Kiểm tra lại Bước 5, đảm bảo đã share template với Service Account

### Lỗi: "Service Account không có quyền truy cập"
→ Kiểm tra quyền share: phải là "Editor", không phải "Viewer"

### Lỗi khi cài đặt dependencies
→ Đảm bảo Python version >= 3.10:
```powershell
python --version
```

### Lỗi khác
→ Chụp màn hình lỗi và liên hệ support

