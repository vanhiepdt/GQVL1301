# 📊 TÓM TẮT DỰ ÁN GQVL

## 🎯 TỔNG QUAN

**Tên dự án**: Hệ thống Quản lý Hợp đồng Tín dụng GQVL  
**Công nghệ**: Web Application + Google Docs API  
**Mục đích**: Tự động hóa việc tạo hợp đồng tín dụng cho người lao động

---

## 🏗️ KIẾN TRÚC HỆ THỐNG

```
┌─────────────┐      ┌──────────────┐      ┌────────────┐
│   React     │◄────►│   FastAPI    │◄────►│ PostgreSQL │
│  Frontend   │      │   Backend    │      │  Database  │
└─────────────┘      └──────┬───────┘      └────────────┘
                            │
                            ▼
                   ┌──────────────────┐
                   │  Google Docs API │
                   │  Google Drive API│
                   └────────┬─────────┘
                            │
                            ▼
                   ┌──────────────────┐
                   │  Google Drive    │
                   │  (Cloud Storage) │
                   └──────────────────┘
```

---

## 📋 TÍNH NĂNG CHÍNH

### 1. Tạo Hợp Đồng Tự Động
- Điền form trên web
- Backend tạo Google Docs từ template
- Tự động thay thế 28+ placeholders
- Lưu trên Google Drive

### 2. Tính Toán Tự Động
- **Địa chỉ**: Tự động ghép từ Tỉnh/Xã/Thôn
- **Thời hạn CCCD**: Tính theo tuổi (25/40/60/Không TH)
- **Số tiền bằng chữ**: Convert số sang chữ tiếng Việt
- **Lịch trả nợ gốc**: 
  - ≤12 tháng: 1 lần
  - 13-60 tháng: Mỗi 24 tháng
  - 61-120 tháng: Mỗi 36 tháng
- **Lãi hàng tháng**: 7.9248%/năm

### 3. Quản Lý Số Hợp Đồng
- Cấp số tự động với Lock mechanism
- Format: `001/2024/HĐ-TD`
- Không trùng lặp

### 4. Phân Quyền
- **Admin**: Quản lý users, xem tất cả hợp đồng, thống kê
- **User**: Tạo hợp đồng, xem hợp đồng của mình

### 5. Export
- Xem online trên Google Docs
- Export sang Word (.docx)
- Export sang PDF

---

## 🛠️ TECH STACK

### Backend
- **Framework**: FastAPI (Python 3.10+)
- **Database**: PostgreSQL 14+
- **ORM**: SQLAlchemy 2.0
- **Auth**: JWT (python-jose)
- **APIs**: Google Docs API, Google Drive API

### Frontend
- **Framework**: React 18 + TypeScript
- **Build**: Vite
- **UI**: Ant Design
- **Router**: React Router v6
- **HTTP**: Axios

### Cloud Services
- **Google Docs API**: Tạo và chỉnh sửa documents
- **Google Drive API**: Lưu trữ và chia sẻ files
- **Service Account**: Authentication

---

## 📊 NGHIỆP VỤ

### Giới Hạn Khoản Vay
- **Số tiền tối đa**: 200,000,000 VNĐ
- **Thời hạn tối đa**: 120 tháng
- **Lãi suất**: 7.9248%/năm (cố định)

### Logic Trả Nợ Gốc
| Thời hạn | Chu kỳ trả gốc |
|----------|----------------|
| ≤ 12 tháng | 1 lần khi đến hạn |
| 13-60 tháng | Mỗi 24 tháng |
| 61-120 tháng | Mỗi 36 tháng |

### Logic Thời Hạn CCCD
| Tuổi khi cấp | Hết hạn khi |
|--------------|-------------|
| < 23 tuổi | 25 tuổi |
| 23-37 tuổi | 40 tuổi |
| 38-57 tuổi | 60 tuổi |
| ≥ 58 tuổi | Không thời hạn |

---

## 📁 CẤU TRÚC DỰ ÁN

```
GQVL/
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── api/endpoints/     # API routes
│   │   ├── core/              # Config, security
│   │   ├── models/            # SQLAlchemy models
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── services/          # Business logic
│   │   │   ├── google_docs_service.py
│   │   │   ├── calculation_service.py
│   │   │   └── number_service.py
│   │   ├── db/                # Database setup
│   │   └── storage/           # File storage
│   ├── service-account-key.json  # Google credentials
│   ├── .env                   # Config
│   └── requirements.txt
│
├── frontend/                   # React Frontend
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/api/
│   │   └── types/
│   └── package.json
│
├── docs/                       # Documentation
│   ├── GOOGLE_CLOUD_SETUP.md
│   ├── PHASE_0_CHECKLIST.md
│   └── PROJECT_SUMMARY.md
│
└── README.md
```

---

## 🚀 ROADMAP

### ✅ Phase 0: Setup Google Cloud (HOÀN THÀNH)
- Tạo cấu trúc dự án
- Hướng dẫn setup Google Cloud
- Script test connection

### ⏳ Phase 1: Backend Core (3-4 ngày)
- Database models
- Authentication (JWT)
- User management APIs

### ⏳ Phase 2: Backend - Google Docs Integration (3-4 ngày)
- GoogleDocsService
- Test create/copy/replace
- Export Word/PDF

### ⏳ Phase 3: Backend - Contract Logic (3-4 ngày)
- CalculationService
- NumberService
- Contract APIs

### ⏳ Phase 4-7: Frontend (13-17 ngày)
- Authentication
- Contract form
- User pages
- Admin pages

### ⏳ Phase 8-9: Testing & Deployment (5-7 ngày)
- Integration testing
- Deployment
- User training

**Tổng thời gian ước tính**: 28-37 ngày (4-5 tuần)

---

## 📞 LIÊN HỆ

- **Developer**: [Tên của bạn]
- **Email**: [Email của bạn]
- **Project**: GQVL Contract System
- **Version**: 1.0.0

---

## 📝 GHI CHÚ

- File `service-account-key.json` KHÔNG được commit lên Git
- Template Google Docs phải được share với Service Account
- Database sẽ setup ở Phase 1
- Frontend sẽ build ở Phase 4

