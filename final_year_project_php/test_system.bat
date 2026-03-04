@echo off
title Prestige Events - System Test
color 0B

echo.
echo ========================================================================
echo              PRESTIGE EVENTS - SYSTEM TEST
echo ========================================================================
echo.
echo This script will test all components of your system.
echo.
pause

set PASS_COUNT=0
set FAIL_COUNT=0
set TOTAL_TESTS=8

:TEST_1
cls
echo ========================================================================
echo TEST 1/8: Checking XAMPP MySQL Service
echo ========================================================================
echo.

netstat -ano | findstr :3306 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [PASS] MySQL is running on port 3306
    set /a PASS_COUNT+=1
) else (
    echo [FAIL] MySQL is NOT running on port 3306
    echo        Start MySQL in XAMPP Control Panel
    set /a FAIL_COUNT+=1
)
echo.
timeout /t 2 >nul

:TEST_2
echo ========================================================================
echo TEST 2/8: Checking Composer Dependencies
echo ========================================================================
echo.

if exist "backend\vendor\autoload.php" (
    echo [PASS] Composer dependencies are installed
    set /a PASS_COUNT+=1
) else (
    echo [FAIL] Composer dependencies NOT found
    echo        Run: cd backend ^&^& composer install
    set /a FAIL_COUNT+=1
)
echo.
timeout /t 2 >nul

:TEST_3
echo ========================================================================
echo TEST 3/8: Checking Backend Configuration
echo ========================================================================
echo.

if exist "backend\.env" (
    echo [PASS] Backend .env file exists
    set /a PASS_COUNT+=1
) else (
    echo [FAIL] Backend .env file NOT found
    echo        Copy backend\.env.example to backend\.env
    set /a FAIL_COUNT+=1
)
echo.
timeout /t 2 >nul

:TEST_4
echo ========================================================================
echo TEST 4/8: Testing Database Connection
echo ========================================================================
echo.

cd backend
php test_db_connection.php >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [PASS] Database connection successful
    set /a PASS_COUNT+=1
) else (
    echo [FAIL] Database connection failed
    echo        Check MySQL is running and credentials in backend\.env
    set /a FAIL_COUNT+=1
)
cd ..
echo.
timeout /t 2 >nul

:TEST_5
echo ========================================================================
echo TEST 5/8: Checking Database Tables
echo ========================================================================
echo.

mysql -u root -p"" prestige_events -e "SHOW TABLES;" >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [PASS] Database tables exist
    set /a PASS_COUNT+=1
) else (
    echo [FAIL] Database tables NOT found
    echo        Import database\schema.sql in phpMyAdmin
    set /a FAIL_COUNT+=1
)
echo.
timeout /t 2 >nul

:TEST_6
echo ========================================================================
echo TEST 6/8: Checking Backend Server
echo ========================================================================
echo.

netstat -ano | findstr :8000 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [PASS] Backend server is running on port 8000
    set /a PASS_COUNT+=1
) else (
    echo [FAIL] Backend server is NOT running
    echo        Run: START_WITH_XAMPP.bat
    set /a FAIL_COUNT+=1
)
echo.
timeout /t 2 >nul

:TEST_7
echo ========================================================================
echo TEST 7/8: Testing API Health Endpoint
echo ========================================================================
echo.

curl -s http://localhost:8000/health >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [PASS] API health endpoint responding
    set /a PASS_COUNT+=1
) else (
    echo [FAIL] API health endpoint NOT responding
    echo        Backend server may not be running
    set /a FAIL_COUNT+=1
)
echo.
timeout /t 2 >nul

:TEST_8
echo ========================================================================
echo TEST 8/8: Checking Frontend Files
echo ========================================================================
echo.

if exist "frontend\public\index.html" (
    if exist "frontend\public\script.js" (
        if exist "frontend\public\api.js" (
            echo [PASS] All frontend files present
            set /a PASS_COUNT+=1
        ) else (
            echo [FAIL] frontend\public\api.js NOT found
            set /a FAIL_COUNT+=1
        )
    ) else (
        echo [FAIL] frontend\public\script.js NOT found
        set /a FAIL_COUNT+=1
    )
) else (
    echo [FAIL] frontend\public\index.html NOT found
    set /a FAIL_COUNT+=1
)
echo.
timeout /t 2 >nul

:RESULTS
cls
echo ========================================================================
echo                         TEST RESULTS
echo ========================================================================
echo.
echo Total Tests: %TOTAL_TESTS%
echo Passed:      %PASS_COUNT%
echo Failed:      %FAIL_COUNT%
echo.

if %FAIL_COUNT% EQU 0 (
    color 0A
    echo ========================================================================
    echo                    ALL TESTS PASSED! ✓
    echo ========================================================================
    echo.
    echo Your system is fully operational!
    echo.
    echo Next steps:
    echo   1. If backend is not running, run: START_WITH_XAMPP.bat
    echo   2. Open frontend\public\index.html with Live Server
    echo   3. Visit: http://localhost:8000/api/events
    echo.
) else (
    color 0C
    echo ========================================================================
    echo                    SOME TESTS FAILED! ✗
    echo ========================================================================
    echo.
    echo Please fix the failed tests above.
    echo.
    echo Common fixes:
    echo   - Start MySQL in XAMPP Control Panel
    echo   - Run: cd backend ^&^& composer install
    echo   - Import database\schema.sql in phpMyAdmin
    echo   - Run: START_WITH_XAMPP.bat to start backend
    echo.
)

echo ========================================================================
echo.

echo Press any key to run detailed diagnostics...
pause >nul

:DETAILED_TESTS
cls
echo ========================================================================
echo                    DETAILED DIAGNOSTICS
echo ========================================================================
echo.

echo 1. MySQL Service Status:
echo ------------------------
netstat -ano | findstr :3306
if %ERRORLEVEL% NEQ 0 (
    echo    MySQL is NOT running
) else (
    echo    MySQL is running
)
echo.

echo 2. Backend Server Status:
echo ------------------------
netstat -ano | findstr :8000
if %ERRORLEVEL% NEQ 0 (
    echo    Backend server is NOT running
) else (
    echo    Backend server is running
)
echo.

echo 3. Database Connection Test:
echo ------------------------
cd backend
php test_db_connection.php
cd ..
echo.

echo 4. API Health Check:
echo ------------------------
curl -s http://localhost:8000/health 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo    API not responding
)
echo.
echo.

echo 5. API Events Endpoint:
echo ------------------------
curl -s http://localhost:8000/api/events 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo    API not responding
)
echo.
echo.

echo 6. File Structure Check:
echo ------------------------
echo    Backend files:
if exist "backend\public\index.php" (echo       ✓ index.php) else (echo       ✗ index.php)
if exist "backend\src\Router.php" (echo       ✓ Router.php) else (echo       ✗ Router.php)
if exist "backend\.env" (echo       ✓ .env) else (echo       ✗ .env)
if exist "backend\vendor\autoload.php" (echo       ✓ vendor\autoload.php) else (echo       ✗ vendor\autoload.php)
echo.
echo    Frontend files:
if exist "frontend\public\index.html" (echo       ✓ index.html) else (echo       ✗ index.html)
if exist "frontend\public\script.js" (echo       ✓ script.js) else (echo       ✗ script.js)
if exist "frontend\public\api.js" (echo       ✓ api.js) else (echo       ✗ api.js)
if exist "frontend\public\styles.css" (echo       ✓ styles.css) else (echo       ✗ styles.css)
echo.
echo    Database files:
if exist "database\schema.sql" (echo       ✓ schema.sql) else (echo       ✗ schema.sql)
if exist "database\seeds.sql" (echo       ✓ seeds.sql) else (echo       ✗ seeds.sql)
echo.

echo ========================================================================
echo                    DIAGNOSTICS COMPLETE
echo ========================================================================
echo.
echo For more help, see: XAMPP_SETUP_GUIDE.md
echo.
pause
