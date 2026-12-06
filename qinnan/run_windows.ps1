param(
    [int]$Port = 8765,
    [switch]$SkipInstall
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path -LiteralPath ".venv\Scripts\python.exe")) {
    Write-Host "Creating local Python environment..."
    if (Get-Command py -ErrorAction SilentlyContinue) {
        & py -3.11 -m venv .venv
    } else {
        & python -m venv .venv
    }
}

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
& $python -c "import sys; assert sys.version_info >= (3, 10), 'Python 3.10+ is required'"

if (-not $SkipInstall) {
    & $python -m pip install -r requirements.txt
}

$env:PYTHONPATH = $PSScriptRoot
$env:PYTHONIOENCODING = "utf-8"
Write-Host "琴南翻译器：http://127.0.0.1:$Port"
& $python -m uvicorn app.main:app --host 127.0.0.1 --port $Port
