@echo off
title Prestige Events - One-Click Startup
color 0A

echo.
echo ========================================================================
echo              PRESTIGE EVENTS - ONE-CLICK STARTUP
echo ========================================================================
echo.
echo This script will start everything you need!
echo.
pause

:CHECK_MYSQL
cls
echo ========================================================================
echo STEP 1: Checking MySQL
echo ========================================================================
echo.

netstat -ano | findstr :3306 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [OK] MySQL is running!
    goto CHECK_DATABASE
) else (
    echo [ERROR] MySQL is NOT running!
    echo.
    echo Please start MySQL in XAMPP Control Panel:
    echo   1. Open XAMPP Control Panel
    echo   2. Click "Start" next to MySQL
    echo   3. Wait for it to turn green
    echo.
    pause
    goto CHECK_MYSQL
)

:CHECK_DATABASE
cls
echo ========================================================================
echo STEP 2: Checking Database
echo ========================================================================
echo.

cd backend
php -r "try { require 'vendor/autoload.php'; use App\Config\Database; use Dotenv\Dotenv; \$dotenv = Dotenv::createImmutable(__DIR__); \$dotenv->load(); \$db = Database::getConnection(); echo 'OK'; } catch (Exception \$e) { echo 'FAIL'; }" >nul 2>&1

if %ERRORLEVEL% EQU 0 (
    echo [OK] Database connection successful!
    cd ..
    goto START_BACKEND
) else (
    cd ..
    echo [ERROR] Database connection failed!
    echo.
    echo Solutions:
    echo   1. Check if database 'prestige_events' exists in phpMyAdmin
    echo   2. Verify backend\.env has correct credentials
    echo   3. Run: setup_database.bat
    echo.
    set /p CONTINUE="Press S to run setup_database.bat, or any key to continue: "
    if /i "%CONTINUE%"=="S" (
        call setup_database.bat
    )
    goto START_BACKEND
)

:START_BACKEND
cls
echo ========================================================================
echo STEP 3: Starting Backend Server
echo ========================================================================
echo.

netstat -ano | findstr :8000 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [WARNING] Port 8000 is already in use!
    echo Backend might already be running.
    echo.
    goto OPEN_BROWSER
) else (
    echo Starting PHP backend server on http://localhost:8000
    echo.
    echo IMPORTANT: A new window will open. DO NOT CLOSE IT!
    echo.
    timeout /t 2 >nul
    
    cd backend\public
    start "Prestige Events Backend - KEEP THIS OPEN" cmd /k "color 0A && echo ======================================== && echo   PRESTIGE EVENTS BACKEND SERVER && echo   Running on http://localhost:8000 && echo ======================================== && echo. && echo DO NOT CLOSE THIS WINDOW! && echo. && echo Press Ctrl+C to stop the server && echo. && php -S localhost:8000"
    cd ..\..
    
    echo Waiting for server to start...
    timeout /t 3 >nul
)

:OPEN_BROWSER
cls
echo ========================================================================
echo STEP 4: Opening Application
echo ========================================================================
echo.

echo Testing backend health...
timeout /t 2 >nul

curl -s http://localhost:8000/health >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [OK] Backend is responding!
    echo.
) else (
    echo [WARNING] Backend might not be ready yet.
    echo Continuing anyway...
    echo.
)

echo Opening application in browser...
echo.

REM Try to detect VS Code Live Server port
set FRONTEND_URL=http://localhost:5500/frontend/public/index.html

echo OPTION 1 (Recommended): Use VS Code Live Server
echo   1. Open VS Code
echo   2. Right-click: frontend\public\index.html
echo   3. Select: "Open with Live Server"
echo   4. Application will open at: %FRONTEND_URL%
echo.
echo OPTION 2: Open directly (may have CORS issues)
echo   Opening: frontend\public\index.html
echo.

set /p OPEN_CHOICE="Press 1 for VS Code Live Server, 2 to open directly, or any key to skip: "

if "%OPEN_CHOICE%"=="2" (
    start "" "%CD%\frontend\public\index.html"
)

:COMPLETE
cls
echo ========================================================================
echo                    SYSTEM STARTED SUCCESSFULLY!
echo ========================================================================
echo.
echo Backend Server:
echo   URL: http://localhost:8000
echo   Status: Running in separate window
echo.
echo Frontend:
echo   Recommended: http://localhost:5500/frontend/public/index.html
echo   Direct: frontend\public\index.html
echo.
echo Quick Links:
echo   - API Health: http://localhost:8000/health
echo   - API Events: http://localhost:8000/api/events
echo   - phpMyAdmin: http://localhost/phpmyadmin
echo.
echo IMPORTANT:
echo   - Keep the backend server window open!
echo   - Use Live Server in VS Code for best experience
echo   - Check browser console (F12) if something doesn't work
echo.
echo Testing:
echo   - Register: http://localhost:5500/frontend/public/register.html
echo   - Login: http://localhost:5500/frontend/public/login.html
echo   - Events: http://localhost:5500/frontend/public/index.html
echo.
echo Troubleshooting:
echo   - If registration fails: Check browser console (F12)
echo   - If events don't load: Run: php diagnose_issues.php
echo   - If backend stops: Restart this script
echo   - For help: See QUICK_FIX_GUIDE.md
echo.
echo ========================================================================
echo.

echo Press any key to open helpful links...
pause >nul

echo.
echo Opening helpful pages...
start "" "http://localhost:8000/health"
timeout /t 1 >nul
start "" "http://localhost:8000/api/events"

echo.
echo All set! Happy coding! 🎉
echo.
pause
