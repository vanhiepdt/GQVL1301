@echo off
echo ========================================
echo Starting GQVL Application
echo ========================================
echo.
echo This will start both Backend and Frontend servers
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to continue...
pause > nul

echo.
echo Starting Backend Server...
start "GQVL Backend" cmd /k "cd /d %~dp0 && start-backend.bat"

timeout /t 3 /nobreak > nul

echo Starting Frontend Server...
start "GQVL Frontend" cmd /k "cd /d %~dp0 && start-frontend.bat"

echo.
echo ========================================
echo Both servers are starting...
echo ========================================
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Close this window to keep servers running
echo Or press any key to exit
pause > nul

