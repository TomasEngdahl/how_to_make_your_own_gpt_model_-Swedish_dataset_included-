Param()
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$repoRoot = (Resolve-Path "$PSScriptRoot\..\").Path
Set-Location $repoRoot

& "$repoRoot\scripts\setup_venv.ps1"

& "$repoRoot\.venv\Scripts\Activate.ps1"

python scripts/download_dataset.py

Write-Host "Setup complete."



