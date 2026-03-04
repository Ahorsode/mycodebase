@echo off
title Prestige Events - Final Fix
color 0A

echo.
echo ========================================================================
echo                    PRESTIGE EVENTS - FINAL FIX
echo ========================================================================
echo.

echo Killing any existing PHP servers...
taskkill /F /IM php.exe >nul 2>&1

echo Waiting 2 seconds...
timeout /t 2 >nul

echo.
echo Starting fresh backend server...
cd backend\public
start "Prestige Events Backend" cmd /k "color 0A && echo ======================================== && echo   BACKEND SERVER RUNNING && echo   http://localhost:8000 && echo ======================================== && echo. && php -S localhost:8000"
cd ..\..

echo Waiting for server to start...
timeout /t 3 >nul

echo.
echo Testing backend...
curl -s http://localhost:8000/health

echo.
echo ========================================================================
echo Backend server started!
echo ========================================================================
echo.
echo Now opening your application...
echo.

timeout /t 2 >nul

echo Opening test page...
start "" "%CD%\test_live.html"

timeout /t 2 >nul

echo Opening main application...
start "" "%CD%\frontend\public\index.html"

echo.
echo ========================================================================
echo                         ALL DONE!
echo ========================================================================
echo.
echo Two browser tabs should have opened:
echo   1. test_live.html - To test the system
echo   2. index.html - Your main application
echo.
echo IMPORTANT:
echo   - Keep the "Backend Server" window open
echo   - If you see errors, check the backend window
echo   - Press F12 in browser to see console
echo.
echo Backend URLs:
echo   - Health: http://localhost:8000/health
echo   - Events: http://localhost:8000/api/events
echo.
pause
