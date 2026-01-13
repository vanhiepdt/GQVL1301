# 🚀 KHỞI ĐỘNG ỨNG DỤNG GQVL

## ⚡ CÁCH NHANH NHẤT

### Double-click file này:
```
start-all.bat
```

Hoặc mở PowerShell/CMD và chạy:
```powershell
.\start-all.bat
```

---

## 📋 CÁC FILE KHỞI ĐỘNG

### 1. `start-all.bat` - Khởi động tất cả (Khuyến nghị)
- Tự động mở 2 cửa sổ terminal
- Backend: http://localhost:8000
- Frontend: http://localhost:3000
- API Docs: http://localhost:8000/docs

### 2. `start-backend.bat` - Chỉ Backend
- Khởi động FastAPI server
- Port: 8000
- Auto-reload khi code thay đổi

### 3. `start-frontend.bat` - Chỉ Frontend
- Khởi động Vite dev server
- Port: 3000
- Hot Module Replacement (HMR)

---

## 🔧 YÊU CẦU

### Trước khi khởi động lần đầu:

1. **Đã cài đặt Python 3.10+**
   ```powershell
   python --version
   ```

2. **Đã cài đặt Node.js 18+**
   ```powershell
   node --version
   npm --version
   ```

3. **Đã cài đặt dependencies:**

   **Backend:**
   ```powershell
   cd backend
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

   **Frontend:**
   ```powershell
   cd frontend
   npm install
   ```

4. **Đã cấu hình .env:**
   - `backend\.env` (copy từ `.env.example`)
   - Điền đầy đủ thông tin Google Cloud

5. **Database đã chạy:**
   - PostgreSQL đang chạy
   - Database đã được tạo

---

## 🌐 TRUY CẬP ỨNG DỤNG

Sau khi khởi động thành công:

### Frontend (Giao diện người dùng)
```
http://localhost:3000
```

### Backend API
```
http://localhost:8000
```

### API Documentation (Swagger)
```
http://localhost:8000/docs
```

### API Documentation (ReDoc)
```
http://localhost:8000/redoc
```

---

## 🔐 TÀI KHOẢN MẶC ĐỊNH

### Admin
- **Username:** `admin`
- **Password:** `admin123`

### User
- **Username:** `user1`
- **Password:** `user123`

---

## ❌ DỪNG ỨNG DỤNG

### Cách 1: Đóng cửa sổ terminal
- Đóng cửa sổ "GQVL Backend"
- Đóng cửa sổ "GQVL Frontend"

### Cách 2: Nhấn Ctrl+C trong terminal
- Trong mỗi cửa sổ terminal, nhấn `Ctrl+C`

---

## 🐛 XỬ LÝ LỖI

### Lỗi: "Port 8000 already in use"
```powershell
# Tìm và kill process đang dùng port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Lỗi: "Port 3000 already in use"
```powershell
# Tìm và kill process đang dùng port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### Lỗi: "venv not found"
```powershell
cd backend
python -m venv .venv
```

### Lỗi: "node_modules not found"
```powershell
cd frontend
npm install
```

### Lỗi: "Database connection failed"
- Kiểm tra PostgreSQL đang chạy
- Kiểm tra `DATABASE_URL` trong `backend\.env`
- Kiểm tra database đã được tạo

---

## 📝 GHI CHÚ

- Backend sử dụng **uvicorn** với `--reload` để tự động restart khi code thay đổi
- Frontend sử dụng **Vite** với HMR để cập nhật nhanh
- Không cần restart khi sửa code, chỉ cần save file

---

## 📚 TÀI LIỆU KHÁC

- [QUICK_START.md](QUICK_START.md) - Hướng dẫn setup ban đầu
- [README.md](README.md) - Tổng quan dự án
- [docs/](docs/) - Tài liệu chi tiết

