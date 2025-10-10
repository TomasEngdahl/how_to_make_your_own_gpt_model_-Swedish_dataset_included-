import os
import pathlib


PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DOWNLOADS_DIR = DATA_DIR / "downloads"
DATASET_XML = DATA_DIR / "dataset.xml"


def get_dataset_url(default: str) -> str:
    return os.environ.get("DATASET_URL", default)




