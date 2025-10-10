#!/usr/bin/env bash
set -euo pipefail

# Ensure uv is installed
if ! command -v uv >/dev/null 2>&1; then
  echo "Error: 'uv' is not installed or not on PATH." >&2
  echo "Install instructions: https://github.com/astral-sh/uv" >&2
  exit 1
fi

# Create .venv for Python 3.12 if missing
if [ ! -d ".venv" ]; then
  echo "Creating .venv (Python 3.12) with uv..."
  uv venv --python 3.12 .venv
fi

# Initialize uv project if pyproject.toml is missing
if [ ! -f "pyproject.toml" ]; then
  echo "Initializing uv project..."
  uv init --name vg-assigment
fi

echo "Syncing base dependencies with uv..."
uv sync

# Decide PyTorch backend extra based on OS and GPU
choose_extra() {
  local os
  os="$(uname -s 2>/dev/null || echo Unknown)"

  # macOS has no CUDA wheels
  if [ "$os" = "Darwin" ]; then
    echo cpu
    return
  fi

  # Detect NVIDIA GPU via nvidia-smi on Linux/Windows (Git Bash)
  if command -v nvidia-smi >/dev/null 2>&1; then
    # Prefer latest first; will fallback if resolution fails
    echo cu128
    return
  fi

  echo cpu
}

try_sync_extra() {
  local extra="$1"
  echo "Attempting uv sync with --extra $extra ..."
  set +e
  uv sync --extra "$extra"
  local status=$?
  set -e
  return $status
}

EXTRA="$(choose_extra)"
if [ "$EXTRA" = "cu128" ]; then
  if ! try_sync_extra cu128; then
    if ! try_sync_extra cu126; then
      if ! try_sync_extra cu118; then
        echo "Falling back to CPU build..."
        try_sync_extra cpu || true
      fi
    fi
  fi
else
  try_sync_extra "$EXTRA" || true
fi

# Register Jupyter kernel for this environment
if command -v python >/dev/null 2>&1; then
  KERNEL_NAME="vg-assignment-py312"
  echo "Registering Jupyter kernel: $KERNEL_NAME"
  python -m ipykernel install --user --name "$KERNEL_NAME" --display-name "Python 3.12 (VG Assignment)" || true
fi

echo "Done. To activate the environment:"
if [ -f .venv/bin/activate ]; then
  echo "  source .venv/bin/activate"
else
  echo "  source .venv/Scripts/activate  # (Git Bash on Windows)"
fi

