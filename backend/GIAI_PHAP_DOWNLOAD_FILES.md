# 🔐 GIẢI PHÁP DOWNLOAD FILES TỪ CLOUD STORAGE

## ⚠️ VẤN ĐỀ HIỆN TẠI

Khi truy cập URL:
```
https://storage.googleapis.com/gqvl-contracts/contracts/TEST002-2026-HĐ-TD.docx
```

Lỗi:
```
Permission 'storage.objects.get' denied on resource
```

**Nguyên nhân:** Bucket có **Public Access Prevention** được bật.

---

## 🎯 2 GIẢI PHÁP

### **Giải pháp 1: Public URLs (Đơn giản)**

**Ưu điểm:**
- ✅ Đơn giản, dễ implement
- ✅ URLs không đổi
- ✅ Phù hợp cho demo/development

**Nhược điểm:**
- ⚠️ Ai có link đều download được
- ⚠️ URLs không hết hạn

**Cách làm:** Xem file `HUONG_DAN_BAT_PUBLIC_ACCESS.md`

---

### **Giải pháp 2: Signed URLs (Bảo mật) ⭐ KHUYẾN NGHỊ**

**Ưu điểm:**
- ✅ Bảo mật cao
- ✅ URLs tự động hết hạn
- ✅ Không cần make bucket public
- ✅ Phù hợp cho production

**Nhược điểm:**
- ⚠️ Phức tạp hơn một chút
- ⚠️ Cần generate URL mỗi lần download

**Đã implement:** ✅ `CloudStorageService.get_signed_url()`

---

## 🚀 IMPLEMENT SIGNED URLs

### **Bước 1: Cập nhật GoogleDocsService**

File: `app/services/google_docs_service.py`

Thay đổi từ:
```python
# Upload PDF
pdf_url = self.cloud_storage.upload_file(
    local_file_path=local_pdf_path,
    destination_blob_name=cloud_pdf_path,
    content_type="application/pdf"
)
```

Thành:
```python
# Upload PDF (không cần public URL)
self.cloud_storage.upload_file(
    local_file_path=local_pdf_path,
    destination_blob_name=cloud_pdf_path,
    content_type="application/pdf"
)

# Generate Signed URL (có thời hạn 7 ngày)
pdf_url = self.cloud_storage.get_signed_url(
    blob_name=cloud_pdf_path,
    expiration_minutes=60 * 24 * 7  # 7 days
)
```

---

### **Bước 2: Cập nhật Contract API**

File: `app/api/endpoints/contracts.py`

Thêm endpoint để generate Signed URL khi cần:

```python
@router.get("/contracts/{contract_id}/download-url")
async def get_contract_download_url(
    contract_id: int,
    file_type: str,  # "pdf" or "docx"
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Generate Signed URL để download file"""
    
    # Get contract
    contract = db.query(Contract).filter(Contract.id == contract_id).first()
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")
    
    # Get blob name
    if file_type == "pdf":
        blob_name = contract.pdf_path
    elif file_type == "docx":
        blob_name = contract.docx_path
    else:
        raise HTTPException(status_code=400, detail="Invalid file type")
    
    if not blob_name:
        raise HTTPException(status_code=404, detail="File not found")
    
    # Generate Signed URL (hết hạn sau 1 giờ)
    cloud_storage = CloudStorageService()
    signed_url = cloud_storage.get_signed_url(
        blob_name=blob_name,
        expiration_minutes=60
    )
    
    return {"url": signed_url, "expires_in_minutes": 60}
```

---

### **Bước 3: Cập nhật Frontend**

File: `src/pages/ContractDetail.jsx`

Thay đổi từ:
```javascript
onClick={() => window.open(contract.pdf_url, '_blank')}
```

Thành:
```javascript
onClick={async () => {
  try {
    const response = await api.get(`/contracts/${contract.id}/download-url?file_type=pdf`);
    window.open(response.data.url, '_blank');
  } catch (error) {
    message.error('Không thể tải file');
  }
}}
```

---

## 📊 SO SÁNH

| Tính năng | Public URLs | Signed URLs |
|-----------|-------------|-------------|
| **Setup** | Dễ | Trung bình |
| **Bảo mật** | Thấp | Cao |
| **Thời hạn** | Vĩnh viễn | Có thời hạn |
| **Bucket public** | Cần | Không cần |
| **Performance** | Nhanh | Nhanh |
| **Phù hợp** | Demo | Production |

---

## 💡 KHUYẾN NGHỊ

### **Cho hiện tại (Demo/Development):**

**Sử dụng Public URLs:**
1. Làm theo `HUONG_DAN_BAT_PUBLIC_ACCESS.md`
2. Tắt Public Access Prevention
3. Make bucket public
4. Test ngay

**Thời gian:** ~5 phút

---

### **Cho tương lai (Production):**

**Chuyển sang Signed URLs:**
1. Implement theo hướng dẫn trên
2. Không cần make bucket public
3. URLs tự động hết hạn
4. Bảo mật cao

**Thời gian:** ~30 phút

---

## 🔧 HÀNH ĐỘNG TIẾP THEO

### **Lựa chọn A: Public URLs (Nhanh)**

```bash
# Làm theo file HUONG_DAN_BAT_PUBLIC_ACCESS.md
# Sau đó test lại URL
```

### **Lựa chọn B: Signed URLs (Bảo mật)**

```bash
# Tôi sẽ implement cho bạn
# Chỉ cần nói: "Implement Signed URLs"
```

---

## 📖 TÀI LIỆU THAM KHẢO

- `HUONG_DAN_BAT_PUBLIC_ACCESS.md` - Hướng dẫn bật public access
- `app/services/cloud_storage_service.py` - CloudStorageService (đã có `get_signed_url()`)
- Google Cloud Docs: https://cloud.google.com/storage/docs/access-control/signed-urls

---

**Bạn muốn dùng giải pháp nào?**

1. **Public URLs** - Nhanh, đơn giản (cho demo)
2. **Signed URLs** - Bảo mật, chuyên nghiệp (cho production)

Hãy cho tôi biết! 🚀

