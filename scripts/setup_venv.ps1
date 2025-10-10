Param()
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Ensure-UvInstalled {
    if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
        Write-Error "'uv' is not installed or not on PATH. Install: https://github.com/astral-sh/uv"
    }
}

Ensure-UvInstalled

if (-not (Test-Path .venv)) {
    Write-Host "Creating .venv (Python 3.12) with uv..."
    uv venv --python 3.12 .venv
}

if (-not (Test-Path pyproject.toml)) {
    Write-Host "Initializing uv project..."
    uv init --name vg-assigment
}

Write-Host "Syncing base dependencies with uv..."
uv sync

function Get-PreferredTorchExtra {
    if ($IsMacOS) { return 'cpu' }
    if (Get-Command nvidia-smi -ErrorAction SilentlyContinue) { return 'cu128' }
    return 'cpu'
}

function Try-UvSyncExtra {
    param([Parameter(Mandatory)][string]$Extra)
    Write-Host "Attempting uv sync --extra $Extra ..."
    try {
        uv sync --extra $Extra
        return $true
    } catch {
        return $false
    }
}

$extra = Get-PreferredTorchExtra
if ($extra -eq 'cu128') {
    if (-not (Try-UvSyncExtra -Extra 'cu128')) {
        if (-not (Try-UvSyncExtra -Extra 'cu126')) {
            if (-not (Try-UvSyncExtra -Extra 'cu118')) {
                Write-Host 'Falling back to CPU build...'
                Try-UvSyncExtra -Extra 'cpu' | Out-Null
            }
        }
    }
} else {
    Try-UvSyncExtra -Extra $extra | Out-Null
}

# Register Jupyter kernel for this environment
try {
    $kernelName = 'vg-assignment-py312'
    Write-Host "Registering Jupyter kernel: $kernelName"
    python -m ipykernel install --user --name $kernelName --display-name "Python 3.12 (VG Assignment)" | Out-Null
} catch {
    Write-Warning "Failed to register Jupyter kernel: $($_.Exception.Message)"
}

Write-Host "Done. To activate the environment: .\.venv\Scripts\activate"

