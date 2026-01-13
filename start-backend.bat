@echo off
echo ========================================
echo Starting GQVL Backend Server
echo ========================================
echo.

cd backend

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Starting FastAPI server...
echo Backend will run at: http://localhost:8000
echo API docs at: http://localhost:8000/docs
echo.

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause

