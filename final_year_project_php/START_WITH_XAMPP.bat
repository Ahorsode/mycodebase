@echo off
title Prestige Events - XAMPP Quick Start
color 0A

echo.
echo ========================================================================
echo              PRESTIGE EVENTS - XAMPP QUICK START
echo ========================================================================
echo.
echo This script will help you start the system with XAMPP.
echo.
pause

:CHECK_XAMPP
cls
echo ========================================================================
echo STEP 1: Checking XAMPP Installation
echo ========================================================================
echo.

if exist "C:\xampp\xampp-control.exe" (
    echo [OK] XAMPP found at C:\xampp\
    set XAMPP_PATH=C:\xampp
    goto CHECK_MYSQL
) else if exist "C:\Program Files\xampp\xampp-control.exe" (
    echo [OK] XAMPP found at C:\Program Files\xampp\
    set XAMPP_PATH=C:\Program Files\xampp
    goto CHECK_MYSQL
) else (
    echo [ERROR] XAMPP not found in default locations
    echo.
    set /p XAMPP_PATH="Enter your XAMPP installation path: "
    if exist "%XAMPP_PATH%\xampp-control.exe" (
        goto CHECK_MYSQL
    ) else (
        echo [ERROR] XAMPP not found at specified path
        pause
        exit /b 1
    )
)

:CHECK_MYSQL
cls
echo ========================================================================
echo STEP 2: Starting XAMPP MySQL
echo ========================================================================
echo.

netstat -ano | findstr :3306 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [OK] MySQL is already running on port 3306!
    echo.
    goto CHECK_DATABASE
) else (
    echo MySQL is not running. Starting XAMPP Control Panel...
    echo.
    echo IMPORTANT: In XAMPP Control Panel, click "Start" for MySQL
    echo.
    start "" "%XAMPP_PATH%\xampp-control.exe"
    echo.
    echo Waiting for you to start MySQL...
    pause
    goto CHECK_MYSQL
)

:CHECK_DATABASE
cls
echo ========================================================================
echo STEP 3: Checking Database
echo ========================================================================
echo.

cd backend
php test_db_connection.php 2>nul
if %ERRORLEVEL% EQU 0 (
    echo.
    echo [OK] Database connection successful!
    cd ..
    goto START_BACKEND
) else (
    cd ..
    echo.
    echo [ERROR] Database connection failed!
    echo.
    echo Opening phpMyAdmin to create database...
    echo.
    start "" "http://localhost/phpmyadmin"
    echo.
    echo In phpMyAdmin:
    echo   1. Click "New" in the left sidebar
    echo   2. Database name: prestige_events
    echo   3. Collation: utf8mb4_unicode_ci
    echo   4. Click "Create"
    echo   5. Click "Import" tab
    echo   6. Choose file: database\schema.sql
    echo   7. Click "Go"
    echo   8. (Optional) Import database\seeds.sql for sample data
    echo.
    pause
    goto CHECK_DATABASE
)

:START_BACKEND
cls
echo ========================================================================
echo STEP 4: Starting Backend Server
echo ========================================================================
echo.

netstat -ano | findstr :8000 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [WARNING] Port 8000 is already in use!
    echo Backend server might already be running.
    echo.
    goto TEST_API
) else (
    echo Starting PHP backend server on http://localhost:8000
    echo.
    echo A new window will open. DO NOT CLOSE IT!
    echo.
    timeout /t 2 >nul
    
    cd backend\public
    start "Prestige Events Backend - DO NOT CLOSE" cmd /k "echo Backend Server Running on http://localhost:8000 && echo. && echo Using XAMPP PHP && echo. && echo Press Ctrl+C to stop && echo. && php -S localhost:8000"
    cd ..\..
    
    echo Waiting for server to start...
    timeout /t 3 >nul
)

:TEST_API
cls
echo ========================================================================
echo STEP 5: Testing API
echo ========================================================================
echo.

echo Testing API health endpoint...
timeout /t 2 >nul
curl -s http://localhost:8000/health >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [OK] Backend API is responding!
    echo.
) else (
    echo [INFO] Testing API manually...
    start "" "http://localhost:8000/health"
    echo.
    echo Check if you see: {"status":"healthy","database":"connected"}
    echo.
    pause
)

:OPEN_FRONTEND
cls
echo ========================================================================
echo STEP 6: Opening Frontend
echo ========================================================================
echo.
echo Opening frontend in browser...
echo.
start "" "%CD%\frontend\public\index.html"
echo.
echo If data doesn't load, check browser console (F12) for errors.
echo.

:COMPLETE
cls
echo ========================================================================
echo                    SYSTEM STARTED WITH XAMPP!
echo ========================================================================
echo.
echo XAMPP Services:
echo   - MySQL: Running on port 3306
echo   - phpMyAdmin: http://localhost/phpmyadmin
echo.
echo Backend Server:
echo   - API: http://localhost:8000
echo   - Health: http://localhost:8000/health
echo   - Events: http://localhost:8000/api/events
echo.
echo Frontend:
echo   - File: frontend\public\index.html
echo   - Recommended: Use VS Code Live Server
echo.
echo IMPORTANT:
echo   - Keep XAMPP MySQL running
echo   - Keep the backend server window open
echo   - Use Live Server in VS Code for best experience
echo.
echo Quick Links:
echo   - phpMyAdmin: http://localhost/phpmyadmin
echo   - API Health: http://localhost:8000/health
echo   - API Events: http://localhost:8000/api/events
echo.
echo Troubleshooting:
echo   - If data doesn't load, check browser console (F12)
echo   - Verify MySQL is running in XAMPP Control Panel
echo   - Check backend window for PHP errors
echo.
echo ========================================================================
echo.
pause
