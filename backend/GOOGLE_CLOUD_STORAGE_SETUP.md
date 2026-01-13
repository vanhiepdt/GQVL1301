# 📦 GOOGLE CLOUD STORAGE - HƯỚNG DẪN SETUP

## 🎯 MỤC TIÊU

Sử dụng Google Cloud Storage thay vì Google Drive để:
- ✅ Không giới hạn storage (có thể mở rộng)
- ✅ Tốc độ upload/download nhanh hơn
- ✅ Chi phí rẻ hơn ($0.02/GB/tháng)
- ✅ Không cần cleanup định kỳ
- ✅ Có thể public files dễ dàng

---

## 📋 BƯỚC 1: TẠO STORAGE BUCKET

### **1.1. Vào Google Cloud Console**

Truy cập: https://console.cloud.google.com/storage

### **1.2. Tạo Bucket mới**

1. Click **"Create bucket"** (hoặc **"Tạo bucket"**)

2. **Đặt tên bucket:**
   ```
   gqvl-contracts
   ```
   - Tên phải unique globally
   - Chỉ dùng: chữ thường, số, dấu gạch ngang (-)
   - Không dùng: chữ hoa, khoảng trắng, ký tự đặc biệt

3. **Choose where to store your data:**
   - **Location type:** Region
   - **Location:** `asia-southeast1` (Singapore)
     - Gần Việt Nam nhất → tốc độ nhanh
     - Chi phí: $0.02/GB/tháng

4. **Choose a storage class:**
   - Chọn: **Standard**
   - Phù hợp cho dữ liệu truy cập thường xuyên

5. **Choose how to control access:**
   - Chọn: **Uniform** (khuyến nghị)
   - Dễ quản lý permissions

6. **Choose how to protect object data:**
   - Để mặc định (không cần soft delete)

7. Click **"Create"**

---

## 📋 BƯỚC 2: CẤP QUYỀN CHO SERVICE ACCOUNT

### **2.1. Lấy email Service Account**

Mở file `service-account-key.json`, tìm dòng:
```json
"client_email": "your-service-account@your-project.iam.gserviceaccount.com"
```

Copy email này.

### **2.2. Grant Access**

1. Trong bucket vừa tạo, click tab **"Permissions"**

2. Click **"Grant Access"** (hoặc **"Cấp quyền truy cập"**)

3. **New principals:**
   - Paste email Service Account vào đây

4. **Select a role:**
   - Tìm và chọn: **"Storage Object Admin"**
   - Role này cho phép: upload, download, delete files

5. Click **"Save"**

---

## 📋 BƯỚC 3: LẤY PROJECT ID

### **3.1. Trong Google Cloud Console**

1. Click vào **Project selector** (góc trên bên trái)
2. Copy **Project ID** (không phải Project Name)

Ví dụ:
- ❌ Project Name: "My Project"
- ✅ Project ID: "my-project-123456"

---

## 📋 BƯỚC 4: CẤU HÌNH .ENV

### **4.1. Mở file `.env`**

Thêm các dòng sau:

```env
# Google Cloud Storage Configuration
GOOGLE_CLOUD_PROJECT_ID=your-project-id-here
GCS_BUCKET_NAME=gqvl-contracts
GOOGLE_SERVICE_ACCOUNT_FILE=service-account-key.json
```

### **4.2. Thay thế giá trị:**

```env
GOOGLE_CLOUD_PROJECT_ID=my-project-123456
GCS_BUCKET_NAME=gqvl-contracts
GOOGLE_SERVICE_ACCOUNT_FILE=service-account-key.json
```

---

## 📋 BƯỚC 5: TEST KẾT NỐI

### **5.1. Chạy test script:**

```bash
cd backend
python test_cloud_storage.py
```

### **5.2. Kết quả mong đợi:**

```
🔧 Testing Google Cloud Storage Integration...
============================================================
✅ CloudStorageService initialized
📦 Bucket: gqvl-contracts

📝 Creating test file...
✅ Created: test_upload.txt

☁️  Uploading to Cloud Storage...
✅ Uploaded: test/test_upload.txt
🔗 Public URL: https://storage.googleapis.com/gqvl-contracts/test/test_upload.txt

🔍 Checking if file exists...
✅ File exists: True

📥 Downloading from Cloud Storage...
✅ Downloaded: test/test_upload.txt

✔️  Verifying downloaded content...
Content:
Đây là file test upload lên Google Cloud Storage!
...

🗑️  Deleting test file from Cloud Storage...
✅ Deleted: True

============================================================
🎉 All tests passed successfully!
```

---

## ✅ HOÀN THÀNH!

Nếu test thành công, bạn đã setup xong Google Cloud Storage!

---

## 💡 TIẾP THEO

Bây giờ bạn có thể:

1. **Tích hợp vào GoogleDocsService:**
   - Upload PDF/DOCX lên Cloud Storage
   - Lưu public URL vào database

2. **Cập nhật Contract API:**
   - Sau khi tạo hợp đồng → upload files
   - Trả về Cloud Storage URLs

3. **Frontend:**
   - Download files từ Cloud Storage URLs
   - Hiển thị preview (nếu cần)

---

## 🔧 TROUBLESHOOTING

### **Lỗi: "Bucket not found"**
- Kiểm tra tên bucket trong `.env`
- Đảm bảo bucket đã được tạo

### **Lỗi: "Permission denied"**
- Kiểm tra Service Account đã được grant quyền
- Role phải là "Storage Object Admin"

### **Lỗi: "Project ID not found"**
- Kiểm tra `GOOGLE_CLOUD_PROJECT_ID` trong `.env`
- Phải là Project ID, không phải Project Name

---

## 📊 CHI PHÍ

**Google Cloud Storage Pricing (asia-southeast1):**

- **Storage:** $0.02/GB/tháng
- **Download (egress):** $0.12/GB
- **Upload (ingress):** FREE
- **Operations:** ~$0.004/1000 requests

**Ví dụ:**
- 1000 hợp đồng × 500KB = 500MB
- Chi phí storage: $0.01/tháng
- Rất rẻ! 💰

---

**Chúc bạn thành công!** 🚀

