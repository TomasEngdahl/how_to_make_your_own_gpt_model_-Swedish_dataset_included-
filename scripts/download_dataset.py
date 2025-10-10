import os
import sys
import bz2
import shutil
import pathlib
import urllib.request


DEFAULT_DATASET_URL = "https://spraakbanken.gu.se/lb/resurser/meningsmangder/da.xml.bz2"


def get_dataset_url() -> str:
    return os.environ.get("DATASET_URL", DEFAULT_DATASET_URL)


def ensure_dirs(path: pathlib.Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def download(url: str, dest: pathlib.Path) -> None:
    with urllib.request.urlopen(url) as response, open(dest, "wb") as out_file:
        shutil.copyfileobj(response, out_file)


def extract_bz2(src_bz2: pathlib.Path, dest_xml: pathlib.Path) -> None:
    with bz2.open(src_bz2, "rb") as f_in, open(dest_xml, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out)


def main() -> int:
    project_root = pathlib.Path(__file__).resolve().parents[1]
    data_dir = project_root / "data"
    downloads_dir = data_dir / "downloads"
    ensure_dirs(downloads_dir)

    dataset_url = get_dataset_url()
    bz2_path = downloads_dir / "dataset.xml.bz2"
    xml_path = data_dir / "dataset.xml"

    try:
        print(f"Downloading dataset from {dataset_url} ...")
        download(dataset_url, bz2_path)
        print(f"Saved: {bz2_path}")
    except Exception as e:
        print("Download failed. You can override via DATASET_URL in .env.")
        print(f"Error: {e}")
        return 2

    try:
        print("Extracting bz2 → xml ...")
        extract_bz2(bz2_path, xml_path)
        print(f"Extracted: {xml_path}")
    except Exception as e:
        print("Extraction failed.")
        print(f"Error: {e}")
        return 3

    return 0


if __name__ == "__main__":
    sys.exit(main())


