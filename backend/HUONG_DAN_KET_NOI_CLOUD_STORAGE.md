# 🚀 HƯỚNG DẪN KẾT NỐI GOOGLE CLOUD STORAGE

## ✅ BẠN CẦN LÀM GÌ?

Bạn đã đăng ký Google Cloud Storage. Bây giờ cần **3 bước đơn giản**:

---

## 📋 BƯỚC 1: LẤY PROJECT ID

### **Cách lấy:**

1. Mở Google Cloud Console: https://console.cloud.google.com
2. Nhìn lên **góc trên bên trái**, click vào **tên project**
3. Một popup hiện ra, bạn sẽ thấy:
   - **Name:** Tên project (VD: "My Project")
   - **ID:** Project ID (VD: "my-project-123456")
4. **Copy cái ID** (không phải Name)

### **Ví dụ:**
```
❌ KHÔNG DÙNG: "My Project" (đây là Name)
✅ DÙNG CÁI NÀY: "my-project-123456" (đây là ID)
```

---

## 📋 BƯỚC 2: TẠO BUCKET

### **Cách tạo:**

1. Vào: https://console.cloud.google.com/storage
2. Click nút **"Create bucket"** (hoặc "Tạo bucket")
3. Điền thông tin:

   **Name your bucket:**
   ```
   gqvl-contracts
   ```
   (Hoặc tên khác, chỉ dùng chữ thường, số, dấu gạch ngang)

   **Choose where to store your data:**
   - Location type: **Region**
   - Location: **asia-southeast1 (Singapore)**

   **Choose a storage class:**
   - Chọn: **Standard**

   **Choose how to control access:**
   - Chọn: **Uniform**

   **Protection tools:**
   - Để mặc định

4. Click **"Create"**

---

## 📋 BƯỚC 3: CẤP QUYỀN CHO SERVICE ACCOUNT

### **Lấy email Service Account:**

1. Mở file `service-account-key.json` trong thư mục `backend/`
2. Tìm dòng có `"client_email"`:
   ```json
   "client_email": "abc-xyz@my-project.iam.gserviceaccount.com"
   ```
3. Copy email này

### **Cấp quyền:**

1. Trong bucket vừa tạo, click tab **"Permissions"**
2. Click nút **"Grant Access"** (hoặc "Cấp quyền truy cập")
3. Điền:
   - **New principals:** Paste email Service Account
   - **Select a role:** Tìm và chọn **"Storage Object Admin"**
4. Click **"Save"**

---

## 📋 BƯỚC 4: CHẠY SETUP WIZARD

### **Cách chạy:**

```bash
cd backend
python setup_cloud_storage.py
```

### **Script sẽ hỏi:**

1. **Project ID:** Nhập ID từ Bước 1
2. **Bucket name:** Nhập tên bucket từ Bước 2 (hoặc Enter để dùng mặc định)
3. **Đã cấp quyền chưa:** Nhấn Enter sau khi hoàn thành Bước 3
4. **Tự động cập nhật .env:** Gõ `y` để tự động thêm vào .env
5. **Chạy test ngay:** Gõ `y` để test kết nối

---

## 📋 BƯỚC 5: KIỂM TRA KẾT QUẢ

### **Nếu thành công, bạn sẽ thấy:**

```
✅ CloudStorageService initialized
📦 Bucket: gqvl-contracts
✅ Uploaded: test/test_upload.txt
✅ Downloaded: test/test_upload.txt
✅ Deleted: True
🎉 All tests passed successfully!
```

### **Nếu lỗi:**

**Lỗi: "Bucket not found"**
- Kiểm tra tên bucket trong `.env`
- Đảm bảo bucket đã được tạo

**Lỗi: "Permission denied"**
- Kiểm tra đã cấp quyền cho Service Account chưa
- Role phải là "Storage Object Admin"

**Lỗi: "Project not found"**
- Kiểm tra Project ID trong `.env`
- Phải là ID, không phải Name

---

## ✅ SAU KHI HOÀN THÀNH

File `.env` của bạn sẽ có thêm:

```env
# Google Cloud Storage Configuration
GOOGLE_CLOUD_PROJECT_ID=my-project-123456
GCS_BUCKET_NAME=gqvl-contracts
GOOGLE_SERVICE_ACCOUNT_FILE=service-account-key.json
```

---

## 🎯 TIẾP THEO

Sau khi setup xong, hệ thống sẽ:

1. ✅ Upload PDF/DOCX lên Cloud Storage
2. ✅ Lưu public URL vào database
3. ✅ User có thể download files từ Cloud Storage
4. ✅ Không giới hạn storage
5. ✅ Không cần cleanup định kỳ

---

## 💰 CHI PHÍ

**Google Cloud Storage rất rẻ:**

- Storage: $0.02/GB/tháng
- Upload: MIỄN PHÍ
- Download: $0.12/GB

**Ví dụ:**
- 1000 hợp đồng × 500KB = 500MB
- Chi phí: **$0.01/tháng** (10 xu/tháng!)

---

## 📞 CẦN TRỢ GIÚP?

Nếu gặp khó khăn, xem thêm:
- `GOOGLE_CLOUD_STORAGE_SETUP.md` - Hướng dẫn chi tiết
- Hoặc hỏi tôi! 😊

---

**Chúc bạn thành công!** 🚀

