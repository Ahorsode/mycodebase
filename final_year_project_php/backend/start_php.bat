@echo off
echo Starting Prestige Events PHP Backend...
echo.

REM Check if composer dependencies are installed
if not exist "vendor\" (
    echo Installing Composer dependencies...
    composer install
    echo.
)

REM Check if .env file exists
if not exist ".env" (
    echo Warning: .env file not found!
    echo Please copy .env.php.example to .env and configure your settings.
    echo.
    pause
    exit /b 1
)

echo Starting PHP development server on http://localhost:8000
echo Press Ctrl+C to stop the server
echo.

cd public
php -S localhost:8000
