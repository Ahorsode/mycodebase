@echo off
echo Starting Client-Server Application...
echo.
echo Make sure you have:
echo 1. Python installed
echo 2. Dependencies installed (pip install -r requirements.txt)
echo 3. MariaDB running
echo 4. .env file configured
echo.
echo Press any key to start the server...
pause >nul

echo Starting Flask server...
python app.py

echo.
echo Server stopped. Press any key to exit...
pause >nul
