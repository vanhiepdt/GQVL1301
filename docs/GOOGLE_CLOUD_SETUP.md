# 🌐 HƯỚNG DẪN SETUP GOOGLE CLOUD PROJECT

## 📋 MỤC TIÊU

Thiết lập Google Cloud Project để sử dụng Google Docs API và Google Drive API cho hệ thống GQVL.

---

## ✅ YÊU CẦU

- Tài khoản Gmail (cá nhân hoặc Google Workspace)
- Trình duyệt web
- Kết nối internet

---

## 🚀 BƯỚC 1: TẠO GOOGLE CLOUD PROJECT

### 1.1. Truy cập Google Cloud Console

```
URL: https://console.cloud.google.com/
```

- Đăng nhập bằng tài khoản Gmail của bạn
- Nếu lần đầu sử dụng, bạn sẽ được yêu cầu đồng ý với Terms of Service

### 1.2. Tạo Project mới

1. Click vào dropdown "Select a project" ở góc trên bên trái
2. Click nút **"NEW PROJECT"**
3. Điền thông tin:
   - **Project name**: `GQVL-Contract-System`
   - **Project ID**: Sẽ tự động tạo (ví dụ: `gqvl-contract-system-123456`)
   - **Location**: Để mặc định (No organization)
4. Click **"CREATE"**
5. Đợi 10-30 giây để project được tạo
6. Click **"SELECT PROJECT"** khi xuất hiện thông báo

✅ **Checkpoint**: Bạn sẽ thấy tên project "GQVL-Contract-System" ở góc trên bên trái.

---

## 🔌 BƯỚC 2: ENABLE GOOGLE APIS

### 2.1. Enable Google Docs API

1. Trong Google Cloud Console, click vào menu ☰ (hamburger menu)
2. Chọn **"APIs & Services"** → **"Library"**
3. Trong ô tìm kiếm, gõ: `Google Docs API`
4. Click vào **"Google Docs API"**
5. Click nút **"ENABLE"**
6. Đợi vài giây để API được kích hoạt

### 2.2. Enable Google Drive API

1. Quay lại **"APIs & Services"** → **"Library"**
2. Tìm kiếm: `Google Drive API`
3. Click vào **"Google Drive API"**
4. Click nút **"ENABLE"**

✅ **Checkpoint**: Vào **"APIs & Services"** → **"Enabled APIs & services"**, bạn sẽ thấy:
- Google Docs API
- Google Drive API

---

## 🔑 BƯỚC 3: TẠO SERVICE ACCOUNT

### 3.1. Tạo Service Account

1. Vào menu ☰ → **"IAM & Admin"** → **"Service Accounts"**
2. Click **"+ CREATE SERVICE ACCOUNT"**
3. Điền thông tin:
   - **Service account name**: `gqvl-backend-service`
   - **Service account ID**: Tự động tạo (ví dụ: `gqvl-backend-service@gqvl-contract-system-123456.iam.gserviceaccount.com`)
   - **Description**: `Backend service for GQVL contract system`
4. Click **"CREATE AND CONTINUE"**

### 3.2. Gán quyền (Grant Access)

1. Trong phần **"Grant this service account access to project"**:
   - Click vào dropdown **"Select a role"**
   - Tìm kiếm: `Editor`
   - Chọn **"Editor"** (hoặc **"Basic"** → **"Editor"**)
2. Click **"CONTINUE"**
3. Bỏ qua phần "Grant users access to this service account"
4. Click **"DONE"**

✅ **Checkpoint**: Bạn sẽ thấy service account mới trong danh sách với email dạng:
```
gqvl-backend-service@gqvl-contract-system-123456.iam.gserviceaccount.com
```
gqvl-backend-service@gqvl-contract-system.iam.gserviceaccount.com
**📝 LƯU Ý QUAN TRỌNG**: Copy email này, bạn sẽ cần nó ở bước sau!

---

## 📥 BƯỚC 4: TẢI CREDENTIALS (SERVICE ACCOUNT KEY)

### 4.1. Tạo Key

1. Trong danh sách Service Accounts, click vào service account vừa tạo
2. Chọn tab **"KEYS"**
3. Click **"ADD KEY"** → **"Create new key"**
4. Chọn **"JSON"**
5. Click **"CREATE"**

### 4.2. Lưu file JSON

- File JSON sẽ tự động download về máy
- Tên file dạng: `gqvl-contract-system-123456-abc123def456.json`
- **Di chuyển file này vào thư mục backend:**

```bash
# Windows PowerShell
Move-Item "C:\Users\YourName\Downloads\gqvl-contract-system-*.json" "D:\GQVL\backend\service-account-key.json"
```

⚠️ **BẢO MẬT**: File này chứa credentials quan trọng, KHÔNG được commit lên Git!

✅ **Checkpoint**: File `service-account-key.json` đã nằm trong thư mục `D:\GQVL\backend\`

---

## 📄 BƯỚC 5: TẠO TEMPLATE GOOGLE DOCS

### 5.1. Upload file Word lên Google Drive

1. Truy cập: https://drive.google.com/
2. Click **"+ New"** → **"File upload"**
3. Chọn file `Hop dong tin dung.docx`
4. Đợi upload xong

### 5.2. Convert sang Google Docs

1. Click phải vào file vừa upload
2. Chọn **"Open with"** → **"Google Docs"**
3. File sẽ được convert sang Google Docs format

### 5.3. Chỉnh sửa Placeholders

1. Trong Google Docs, tìm và thay thế tất cả `[[` bằng `{{`
2. Tìm và thay thế tất cả `]]` bằng `}}`

**Ví dụ:**
```
Trước:  Số: [[sohopdong]]/20[[namhopdong]]/HĐ-TD
Sau:    Số: {{sohopdong}}/20{{namhopdong}}/HĐ-TD
```

**Cách nhanh:**
- Nhấn `Ctrl+H` (Find and Replace)
- Find: `[[` → Replace: `{{` → Replace all
- Find: `]]` → Replace: `}}` → Replace all

### 5.4. Đổi tên file

1. Click vào tên file ở góc trên bên trái
2. Đổi tên thành: `GQVL Contract Template`
3. Nhấn Enter

### 5.5. Lấy Template ID

1. Nhìn vào URL của Google Docs:
```
https://docs.google.com/document/d/1abc...xyz/edit
                                   ^^^^^^^^^^^
                                   Template ID
```
2. Copy phần ID (giữa `/d/` và `/edit`)

**📝 LƯU Ý**: Lưu Template ID này, bạn sẽ cần nó!

### 5.6. Share Template với Service Account

1. Click nút **"Share"** ở góc trên bên phải
2. Paste email của Service Account (từ Bước 3.2):
   ```
   gqvl-backend-service@gqvl-contract-system-123456.iam.gserviceaccount.com
   ```
3. Chọn quyền: **"Editor"**
4. **BỎ TICK** ô "Notify people"
5. Click **"Share"** hoặc **"Send"**

✅ **Checkpoint**: Template đã được share với Service Account

---

## 🎉 HOÀN THÀNH!

Bạn đã hoàn thành Phase 0! Bây giờ bạn có:

- ✅ Google Cloud Project
- ✅ Google Docs API & Drive API đã enable
- ✅ Service Account với credentials
- ✅ File `service-account-key.json`
- ✅ Template Google Docs với placeholders `{{}}`
- ✅ Template ID

---

## 📝 THÔNG TIN CẦN LƯU

Ghi lại các thông tin sau (bạn sẽ cần chúng):

```
Project ID: _______________________________
Service Account Email: _______________________________
Template ID: _______________________________
```

---

## ⏭️ BƯỚC TIẾP THEO

Chuyển sang **Phase 1: Backend Setup** để test connection với Google APIs!

