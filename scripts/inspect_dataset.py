"""Inspect dataset files and directory structure."""

from pathlib import Path

DATA_ROOT = Path("data/raw/drive_and_act")

def main():
    if not DATA_ROOT.exists():
        print(f"Dataset directory not found: {DATA_ROOT}")
        return

    for path in DATA_ROOT.rglob("*"):
        if path.is_file():
            print(path, path.stat().st_size, "bytes")

if __name__ == "__main__":
    main()
