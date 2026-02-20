@echo off
setlocal

set "PROJECT_PATH=%~dp0"

echo ==============================================
echo Launching Face Recognition Attendance Management System...
echo ==============================================

:: Make sure venv exists
if not exist "%PROJECT_PATH%.venv" (
echo.
echo ❌ Virtual environment not found!
echo Please run bootstrap.bat first.
pause
exit /b 1
)

:: Activate virtual environment
call "%PROJECT_PATH%.venv\Scripts\activate.bat"

echo Using Python:
"%PROJECT_PATH%.venv\Scripts\python.exe" --version

echo.
echo Launching FRAMS Dashboard...
echo.

:: --------- Run your application ---------
"%PROJECT_PATH%.venv\Scripts\python.exe" login.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ❌ Application exited with error code %ERRORLEVEL%
    pause
)

endlocal
