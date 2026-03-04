@echo off
echo ================================================================================
echo Prestige Events - Windows Installation Script
echo ================================================================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo WARNING: Not running as administrator. Some installations may fail.
    echo Right-click this file and select "Run as administrator" for best results.
    echo.
    pause
)

echo Step 1: Checking Prerequisites...
echo ================================================================================
echo.

REM Check if Chocolatey is installed
where choco >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Chocolatey not found. Installing Chocolatey...
    echo.
    powershell -NoProfile -ExecutionPolicy Bypass -Command "Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))"
    
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Failed to install Chocolatey.
        echo Please install manually from https://chocolatey.org/install
        pause
        exit /b 1
    )
    
    echo Chocolatey installed successfully!
    echo Please close this window and run the script again.
    pause
    exit /b 0
) else (
    echo ✓ Chocolatey is installed
)

echo.
echo Step 2: Installing PHP 8.1...
echo ================================================================================
echo.

where php >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Installing PHP...
    choco install php -y
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Failed to install PHP
        pause
        exit /b 1
    )
    echo ✓ PHP installed successfully
) else (
    echo ✓ PHP is already installed
    php -v
)

echo.
echo Step 3: Installing Composer...
echo ================================================================================
echo.

where composer >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Installing Composer...
    choco install composer -y
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Failed to install Composer
        pause
        exit /b 1
    )
    echo ✓ Composer installed successfully
) else (
    echo ✓ Composer is already installed
    composer --version
)

echo.
echo Step 4: Installing MySQL...
echo ================================================================================
echo.

where mysql >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Installing MySQL...
    choco install mysql -y
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Failed to install MySQL
        pause
        exit /b 1
    )
    echo ✓ MySQL installed successfully
    echo.
    echo IMPORTANT: Please set a root password for MySQL:
    echo Run: mysqladmin -u root password "your_password"
) else (
    echo ✓ MySQL is already installed
    mysql --version
)

echo.
echo Step 5: Installing Backend Dependencies...
echo ================================================================================
echo.

if exist "backend\composer.json" (
    cd backend
    echo Installing PHP packages via Composer...
    composer install
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Failed to install Composer dependencies
        cd ..
        pause
        exit /b 1
    )
    cd ..
    echo ✓ Backend dependencies installed
) else (
    echo WARNING: backend\composer.json not found
    echo Make sure you're running this from the project root directory
)

echo.
echo Step 6: Setting up Environment Configuration...
echo ================================================================================
echo.

if not exist "backend\.env" (
    if exist "backend\.env.example" (
        echo Creating .env file from template...
        copy "backend\.env.example" "backend\.env"
        echo ✓ .env file created
        echo.
        echo IMPORTANT: Edit backend\.env and set your database password!
        echo Open backend\.env in a text editor and update:
        echo   - DB_PASSWORD=your_mysql_password
        echo   - SECRET_KEY=your-random-secret-key
    ) else (
        echo WARNING: backend\.env.example not found
    )
) else (
    echo ✓ .env file already exists
)

echo.
echo Step 7: Database Setup Instructions...
echo ================================================================================
echo.
echo To complete the setup, you need to:
echo.
echo 1. Set MySQL root password (if not done):
echo    mysqladmin -u root password "your_password"
echo.
echo 2. Create the database:
echo    mysql -u root -p -e "CREATE DATABASE prestige_events"
echo.
echo 3. Import the schema:
echo    mysql -u root -p prestige_events ^< database\schema.sql
echo.
echo 4. (Optional) Import sample data:
echo    mysql -u root -p prestige_events ^< database\seeds.sql
echo.
echo 5. Update backend\.env with your MySQL password
echo.

echo.
echo ================================================================================
echo Installation Summary
echo ================================================================================
echo.
echo ✓ Chocolatey package manager
echo ✓ PHP 8.1+
echo ✓ Composer
echo ✓ MySQL
echo ✓ Backend dependencies (Composer packages)
echo ✓ Environment configuration template
echo.
echo Next Steps:
echo 1. Set MySQL root password
echo 2. Create database and import schema (see instructions above)
echo 3. Edit backend\.env with your settings
echo 4. Run: start_system.bat to start the application
echo.
echo ================================================================================
echo Installation Complete!
echo ================================================================================
echo.

pause
