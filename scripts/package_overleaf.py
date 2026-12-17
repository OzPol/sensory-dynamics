"""Build an uploadable Overleaf project from tracked manuscript sources."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SOURCES = ("main.tex", "references.bib")


def main() -> None:
    output = ROOT / "dist" / "sensory-dynamics-overleaf.zip"
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for name in SOURCES:
            archive.write(ROOT / "manuscript" / name, arcname=name)
    print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()
