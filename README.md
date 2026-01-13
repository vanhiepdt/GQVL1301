# 🏦 HỆ THỐNG GQVL - QUẢN LÝ HỢP ĐỒNG TÍN DỤNG

Hệ thống web quản lý hợp đồng tín dụng cho người lao động, sử dụng Google Docs API để tự động tạo hợp đồng.

## 🎯 TÍNH NĂNG CHÍNH

- ✅ Tạo hợp đồng tín dụng tự động từ template Google Docs
- ✅ Cấp số hợp đồng tự động với cơ chế lock
- ✅ Tính toán tự động: lãi suất, lịch trả nợ, số tiền bằng chữ
- ✅ Tự động tính thời hạn CCCD theo tuổi
- ✅ Quản lý địa giới hành chính (Tỉnh/Xã/Thôn)
- ✅ Hệ thống phân quyền (Admin/User)
- ✅ Export hợp đồng sang Word (.docx) và PDF
- ✅ Lưu trữ trên Google Drive

## 🛠️ CÔNG NGHỆ

### Backend
- FastAPI (Python 3.10+)
- PostgreSQL
- SQLAlchemy 2.0
- Google Docs API
- Google Drive API
- JWT Authentication

### Frontend
- React 18 + TypeScript
- Vite
- Ant Design
- React Router v6
- Axios

## 📋 YÊU CẦU HỆ THỐNG

- Python 3.10 trở lên
- Node.js 18 trở lên
- PostgreSQL 14 trở lên
- Tài khoản Gmail (để sử dụng Google APIs)

## 🚀 HƯỚNG DẪN CÀI ĐẶT

### Phase 0: Setup Google Cloud (ĐANG THỰC HIỆN)

**Bước 1: Làm theo hướng dẫn chi tiết**

Mở file và làm theo từng bước:
```
docs/GOOGLE_CLOUD_SETUP.md
```

**Bước 2: Sau khi hoàn thành, bạn sẽ có:**
- ✅ Google Cloud Project
- ✅ Service Account credentials (`service-account-key.json`)
- ✅ Template Google Docs với placeholders `{{}}`
- ✅ Template ID

**Bước 3: Cấu hình Backend**

1. Copy file `.env.example` thành `.env`:
```powershell
Copy-Item backend\.env.example backend\.env
```

2. Mở file `backend\.env` và điền thông tin:
```env
# Thông tin từ Google Cloud Setup
GOOGLE_DOCS_TEMPLATE_ID=your-template-id-here

# Database (sẽ setup sau)
DATABASE_URL=postgresql://postgres:password@localhost:5432/gqvl

# JWT Secret (tạo random string)
SECRET_KEY=your-secret-key-here
```

**Bước 4: Cài đặt Python dependencies**

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Bước 5: Test Google API Connection**

```powershell
python test_google_api.py
```

Nếu thành công, bạn sẽ thấy:
```
🎉 TẤT CẢ TESTS ĐỀU THÀNH CÔNG!
✅ Google APIs đã sẵn sàng sử dụng!
```

### Phase 1-9: Sẽ cập nhật sau

## 📁 CẤU TRÚC DỰ ÁN

```
GQVL/
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── api/               # API endpoints
│   │   ├── core/              # Config, security
│   │   ├── models/            # Database models
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── services/          # Business logic
│   │   ├── templates/         # (Không dùng - dùng Google Docs)
│   │   └── storage/           # File storage
│   ├── service-account-key.json  # Google credentials (gitignored)
│   ├── .env                   # Environment variables (gitignored)
│   ├── requirements.txt       # Python dependencies
│   └── test_google_api.py     # Test script
│
├── frontend/                   # React Frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/             # Page components
│   │   ├── services/          # API services
│   │   └── types/             # TypeScript types
│   └── package.json
│
├── docs/                       # Documentation
│   └── GOOGLE_CLOUD_SETUP.md  # Setup guide
│
├── templates/                  # (Sẽ chứa file Word gốc)
└── README.md                   # File này
```

## 📚 TÀI LIỆU

- [Hướng dẫn Setup Google Cloud](docs/GOOGLE_CLOUD_SETUP.md)
- API Documentation: (Sẽ cập nhật)
- User Guide: (Sẽ cập nhật)

## 🔐 BẢO MẬT

**QUAN TRỌNG**: Các file sau KHÔNG ĐƯỢC commit lên Git:
- `backend/service-account-key.json` - Google credentials
- `backend/.env` - Environment variables
- `backend/storage/` - Uploaded files

Đã được thêm vào `.gitignore`

## 📞 HỖ TRỢ

Nếu gặp vấn đề trong quá trình setup, vui lòng:
1. Kiểm tra lại từng bước trong `docs/GOOGLE_CLOUD_SETUP.md`
2. Chạy `python test_google_api.py` để xem lỗi cụ thể
3. Liên hệ team support

## 📝 CHANGELOG

### Phase 0 (Đang thực hiện)
- ✅ Tạo cấu trúc thư mục
- ✅ Hướng dẫn setup Google Cloud
- ✅ Script test connection
- ⏳ Đang chờ user hoàn thành setup

## 📄 LICENSE

Copyright © 2024 GQVL

