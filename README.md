# VG Micro-lesson — Tiny GPT on Swedish News

This repository contains a self-contained micro-lesson that guides you to build and train a tiny GPT-like model on a Swedish news dataset. The lesson is designed for ~30 minutes of active work and supports ≤ 16 GB VRAM GPUs.

Start at `index.html` (the authoritative guide): it covers prerequisites, environment setup, notebook execution order, verification, and troubleshooting.

## Quick start

- Windows (PowerShell):
  ```
  powershell -ExecutionPolicy Bypass -File scripts\run_lesson.ps1
  ```
- Linux/macOS:
  ```
  bash scripts/run_lesson.sh
  ```

This creates `.venv`, installs dependencies, and downloads the dataset. To override the dataset URL, copy `.env.example` to `.env` and set `DATASET_URL`.

## Run the lesson

- Open `notebooks/notebook.ipynb` and run cells in order.
- Step 4 trains a small model (16 GB-friendly preset). Step 5 is inference-only and shows greedy vs sampled predictions.

## Verify (auto-checks)

```bash
python src/verify.py
```

This writes `progress/receipt.json` and `progress/lesson_progress.json` with environment/data checks and (in later versions) objective metrics.

## PyTorch backend (uv extras)

If needed, select a backend before syncing:

- CPU: `uv sync --extra cpu`
- CUDA 12.8: `uv sync --extra cu128`
- CUDA 12.6: `uv sync --extra cu126`
- CUDA 11.8: `uv sync --extra cu118`

## Dependency pinning

This project uses `pyproject.toml` + `uv.lock` as the single source of truth for pinned dependencies. No `requirements.txt` is needed.

## Submission packaging

Create the submission archive from the project root:

```
zip -r VG_<Firstname>_<Lastname>_<YYYYMMDD>.zip \
  index.html README.md LICENSE DATA_LICENSES.md \
  pyproject.toml uv.lock \
  notebooks/ src/ scripts/ progress/ data/
```

## Licensing

- Student-produced content in this repo is under Apache 2.0 (see `LICENSE`).
- Third-party datasets/models and their licenses are listed in `DATA_LICENSES.md`.
