<#
PowerShell helper to create a venv, install requirements, and run the FastAPI app.
Run this from the `shopify-insights-fetcher` folder in PowerShell:
    .\run.ps1
#>

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $scriptPath

# Create venv if missing
if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment .venv..."
    python -m venv .venv
}

# Activate venv
Write-Host "Activating virtual environment..."
& .\.venv\Scripts\Activate.ps1

# Install/upgrade pip and dependencies
Write-Host "Upgrading pip and installing requirements..."
pip install --upgrade pip
pip install -r requirements.txt

# Ensure .env exists in src
if (-not (Test-Path ".\src\.env")) {
    Write-Host "No .env found in src/. Copying .env.example to src/.env (please edit values as needed)..."
    Copy-Item -Path ".\src\.env.example" -Destination ".\src\.env" -Force
}

# Start Uvicorn from src folder
Set-Location .\src
Write-Host "Starting Uvicorn (http://localhost:8000)..."
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
