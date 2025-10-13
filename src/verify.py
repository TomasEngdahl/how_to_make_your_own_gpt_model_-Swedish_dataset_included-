import json
import pathlib
import sys
from typing import Optional


def main() -> int:
    project_root = pathlib.Path(__file__).resolve().parents[1]
    progress_dir = project_root / "progress"
    progress_dir.mkdir(parents=True, exist_ok=True)
    receipt_path = progress_dir / "receipt.json"
    lesson_progress_path = progress_dir / "lesson_progress.json"

    data_dir = project_root / "data"
    dataset_xml = data_dir / "dataset.xml"

    # Try to report GPU availability
    gpu_info: Optional[str]
    try:
        import torch  # type: ignore

        if torch.cuda.is_available():
            device_count = torch.cuda.device_count()
            device_name = torch.cuda.get_device_name(0) if device_count > 0 else "unknown"
            gpu_info = f"cuda_available={True}; count={device_count}; name={device_name}"
        else:
            gpu_info = "cuda_available=False"
    except Exception:
        gpu_info = None

    result = {
        "checks": {
            "dataset_present": dataset_xml.exists(),
        },
        "paths": {
            "dataset_xml": str(dataset_xml),
        },
        "environment": {
            "gpu": gpu_info,
        },
        "student_progress": {
            "tokenizer": False,
            "embeddings": False,
            "attention": False,
        },
    }

    payload = json.dumps(result, indent=2)
    receipt_path.write_text(payload, encoding="utf-8")
    lesson_progress_path.write_text(payload, encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0 if result["checks"]["dataset_present"] else 1


if __name__ == "__main__":
    sys.exit(main())


