@echo off
echo ========================================
echo Prestige Events Management System
echo PHP Backend + Frontend
echo ========================================
echo.

REM Check if composer is installed
where composer >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Error: Composer is not installed or not in PATH
    echo Please install Composer from https://getcomposer.org/
    pause
    exit /b 1
)

REM Check if PHP is installed
where php >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Error: PHP is not installed or not in PATH
    echo Please install PHP 8.1 or higher
    pause
    exit /b 1
)

REM Install backend dependencies if needed
if not exist "backend\vendor\" (
    echo Installing backend dependencies...
    cd backend
    composer install
    cd ..
    echo.
)

REM Check if .env file exists
if not exist "backend\.env" (
    echo Warning: backend\.env file not found!
    echo Please copy backend\.env.php.example to backend\.env and configure your settings.
    echo.
    pause
    exit /b 1
)

echo Starting Backend Server (PHP) on http://localhost:8000
echo Starting Frontend Server on http://localhost:5500 (or use Live Server in VS Code)
echo.
echo Press Ctrl+C to stop the backend server
echo.

REM Start backend server
cd backend\public
start "Prestige Events Backend" php -S localhost:8000

echo.
echo Backend is running at: http://localhost:8000
echo API Health Check: http://localhost:8000/health
echo.
echo For the frontend:
echo - Open frontend\index.html with Live Server extension in VS Code
echo - Or use any other local web server
echo.
pause
