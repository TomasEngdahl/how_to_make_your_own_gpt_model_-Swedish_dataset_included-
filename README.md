## Task 1 setup summary

- Use `scripts/setup_venv.sh` (bash) or `scripts/setup_venv.ps1` (PowerShell) to create `.venv` via uv and initialize the project.
- Run `scripts/run_lesson.sh` or `scripts/run_lesson.ps1` to download and extract the dataset.
- Optional: set `DATASET_URL` to override the dataset source.

Verify:

```
python src/verify.py
```

## Notes

- This repository currently contains only Task 1 (setup and dataset download). Lesson content will be added later.

### PyTorch backend selection (uv extras)

- CPU: `uv sync --extra cpu`
- CUDA 12.8: `uv sync --extra cu128`
- CUDA 12.6: `uv sync --extra cu126`
- CUDA 11.8: `uv sync --extra cu118`
