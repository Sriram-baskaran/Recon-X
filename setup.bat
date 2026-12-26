@echo off
:: Recon-X Windows setup (Command Prompt)

echo === Recon-X Windows Setup ===

:: Check for python
where python >nul 2>&1
if errorlevel 1 (
    echo Python not found. Install from https://www.python.org/downloads/windows/ and enable 'Add Python to PATH'.
    pause
    exit /b 1
)

echo Python found.

:: Remove old Linux venv if present (not compatible with Windows)
if exist "venv" (
    echo Removing incompatible Linux venv...
    rmdir /s /q venv
)

:: Create fresh virtual environment
echo Creating virtual environment...
python -m venv venv

:: Activate
call venv\Scripts\activate.bat

:: Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo === Setup complete ===
echo Run:  python main.py scan example.com
echo Or install globally:  pip install .  then run:  recon-x scan example.com
pause
