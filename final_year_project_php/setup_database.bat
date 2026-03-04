@echo off
echo ================================================================================
echo Prestige Events - Database Setup
echo ================================================================================
echo.

REM Check if MySQL is running
net start | findstr /i "MySQL" >nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: MySQL service is not running
    echo.
    echo Starting MySQL service...
    net start MySQL80
    if %ERRORLEVEL% NEQ 0 (
        echo Failed to start MySQL. Please start it manually.
        echo Try: net start MySQL80
        pause
        exit /b 1
    )
    echo MySQL started successfully!
    echo.
)

echo MySQL service is running
echo.

REM Prompt for MySQL root password
set /p MYSQL_PASSWORD="Enter MySQL root password: "
echo.

echo Step 1: Testing MySQL connection...
echo ================================================================================
mysql -u root -p%MYSQL_PASSWORD% -e "SELECT 1" >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Cannot connect to MySQL with provided password
    echo Please check your MySQL root password
    pause
    exit /b 1
)
echo ✓ MySQL connection successful
echo.

echo Step 2: Creating database 'prestige_events'...
echo ================================================================================
mysql -u root -p%MYSQL_PASSWORD% -e "CREATE DATABASE IF NOT EXISTS prestige_events CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to create database
    pause
    exit /b 1
)
echo ✓ Database created successfully
echo.

echo Step 3: Importing database schema...
echo ================================================================================
if not exist "database\schema.sql" (
    echo ERROR: database\schema.sql not found
    echo Make sure you're running this from the project root directory
    pause
    exit /b 1
)

mysql -u root -p%MYSQL_PASSWORD% prestige_events < database\schema.sql
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to import schema
    pause
    exit /b 1
)
echo ✓ Schema imported successfully
echo.

echo Step 4: Do you want to import sample data? (Y/N)
set /p IMPORT_SEEDS="Import sample data? (Y/N): "
if /i "%IMPORT_SEEDS%"=="Y" (
    if exist "database\seeds.sql" (
        echo Importing sample data...
        mysql -u root -p%MYSQL_PASSWORD% prestige_events < database\seeds.sql
        if %ERRORLEVEL% NEQ 0 (
            echo WARNING: Failed to import sample data
        ) else (
            echo ✓ Sample data imported successfully
        )
    ) else (
        echo WARNING: database\seeds.sql not found
    )
    echo.
)

echo Step 5: Updating backend/.env file...
echo ================================================================================
if not exist "backend\.env" (
    if exist "backend\.env.php.example" (
        echo Creating .env file from template...
        copy "backend\.env.php.example" "backend\.env" >nul
        echo ✓ .env file created
    ) else (
        echo ERROR: backend\.env.php.example not found
        pause
        exit /b 1
    )
)

REM Update password in .env file
powershell -Command "(Get-Content 'backend\.env') -replace 'DB_PASSWORD=.*', 'DB_PASSWORD=%MYSQL_PASSWORD%' | Set-Content 'backend\.env'"
echo ✓ Database password updated in .env file
echo.

echo Step 6: Verifying database setup...
echo ================================================================================
cd backend
php test_db_connection.php
cd ..
echo.

echo ================================================================================
echo Database Setup Complete!
echo ================================================================================
echo.
echo Database: prestige_events
echo Host: localhost
echo Port: 3306
echo User: root
echo.
echo Next steps:
echo 1. Start the backend: cd backend ^&^& start_php.bat
echo 2. Start the frontend: Open frontend/public/index.html with Live Server
echo 3. Test: http://localhost:8000/health
echo.
pause
