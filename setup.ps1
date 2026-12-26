# Recon-X Windows setup (PowerShell)
# Run in an elevated PowerShell if execution policy blocks script execution:
#   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

$ErrorActionPreference = "Stop"

Write-Host "=== Recon-X Windows Setup ===" -ForegroundColor Cyan

# Check for python
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
        Write-Error "Python not found. Install from https://www.python.org/downloads/windows/ and enable 'Add Python to PATH'."
        exit 1
    }
    Write-Host "Using 'py' launcher..." -ForegroundColor Yellow
    $pythonCmd = "py"
} else {
    $pythonCmd = "python"
}

Write-Host "Python: $pythonCmd" -ForegroundColor Green

# Remove old Linux venv if present (not compatible with Windows)
if (Test-Path "venv") {
    Write-Host "Removing incompatible Linux venv..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force venv
}

# Create fresh virtual environment
Write-Host "Creating virtual environment..." -ForegroundColor Cyan
& $pythonCmd -m venv venv

# Activate
$activateScript = Join-Path $PSScriptRoot "venv\Scripts\Activate.ps1"
Write-Host "Activating virtual environment..." -ForegroundColor Cyan
& $activateScript

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Cyan
pip install -r requirements.txt

Write-Host "" -ForegroundColor Cyan
Write-Host "=== Setup complete ===" -ForegroundColor Green
Write-Host "Run:  python main.py scan example.com" -ForegroundColor Green
Write-Host "Or install globally:  pip install .  then run:  recon-x scan example.com" -ForegroundColor Green
