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
    checkpoint_path = project_root / "minigpt_checkpoint.pt"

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

    # Load student progress (if present)
    try:
        progress = json.loads(lesson_progress_path.read_text(encoding="utf-8"))
    except Exception:
        progress = {}

    tokenizer_ok = bool(progress.get("tokenizer_passed", False))
    embeddings_ok = bool(progress.get("embeddings_passed", False))
    attention_ok = bool(progress.get("attention_passed", False))
    training_ran = bool(progress.get("training_ran", False))
    avg_loss = progress.get("avg_train_loss", None)

    # Training considered OK if training was executed (no artifact requirement)
    training_ok = training_ran

    result = {
        "checks": {
            "dataset_present": dataset_xml.exists(),
            "checkpoint_present": checkpoint_path.exists(),
            "tokenizer_pass": tokenizer_ok,
            "embeddings_pass": embeddings_ok,
            "attention_pass": attention_ok,
            "training_pass": training_ok,
        },
        "paths": {
            "dataset_xml": str(dataset_xml),
            "checkpoint": str(checkpoint_path),
        },
        "environment": {
            "gpu": gpu_info,
        },
        "metrics": {
            "avg_train_loss": avg_loss,
        },
        "overall_pass": all([
            dataset_xml.exists(),
            tokenizer_ok,
            embeddings_ok,
            attention_ok,
            training_ok,
        ]),
    }

    payload = json.dumps(result, indent=2)
    receipt_path.write_text(payload, encoding="utf-8")
    print(payload)
    # Do not overwrite the student's lesson_progress.json here
    return 0 if result["overall_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())


