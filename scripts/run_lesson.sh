#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

cd "$REPO_ROOT"

# Setup environment and project
"$REPO_ROOT/scripts/setup_venv.sh"

# Activate venv for the rest of this script (support Git Bash on Windows)
if [ -f .venv/bin/activate ]; then
  # Unix-like
  # shellcheck disable=SC1091
  source .venv/bin/activate
elif [ -f .venv/Scripts/activate ]; then
  # Windows venv layout under Git Bash
  # shellcheck disable=SC1091
  source .venv/Scripts/activate
else
  echo "Could not find venv activation script. Ensure .venv exists." >&2
  exit 1
fi

# Download and extract dataset
python scripts/download_dataset.py

echo "Setup complete."

