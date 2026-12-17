"""Retrieve the exact ERP CORE inputs used by the auditory benchmark."""

import argparse
import hashlib
import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "site/data/source/erp-core-inputs.json"


def download(file: dict, directory: Path) -> None:
    destination = directory / file["name"]
    if destination.is_file():
        with destination.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() == file["sha256"]:
                print(destination)
                return

    digest = hashlib.sha256()
    temporary_path = None
    try:
        with NamedTemporaryFile(dir=directory, delete=False) as temporary:
            temporary_path = Path(temporary.name)
            with urlopen(file["url"], timeout=60) as response:
                while block := response.read(1024 * 1024):
                    digest.update(block)
                    temporary.write(block)
        if digest.hexdigest() != file["sha256"]:
            raise ValueError(f"SHA-256 mismatch for {file['name']}")
        temporary_path.replace(destination)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
    print(destination)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data/erp-core"))
    args = parser.parse_args()
    files = json.loads(MANIFEST.read_text(encoding="utf-8"))["files"]
    args.output.mkdir(parents=True, exist_ok=True)
    for file in files:
        download(file, args.output)


if __name__ == "__main__":
    main()
