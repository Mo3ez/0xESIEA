# KasVault AI — 1-Click Live Demo Launcher (Windows PowerShell)
Set-Location $PSScriptRoot
Write-Host "Starting KasVault AI on http://127.0.0.1:8000 (Kaspa testnet-10 10 BPS)..." -ForegroundColor Cyan
.\.venv\Scripts\uvicorn.exe app:app --host 127.0.0.1 --port 8000
