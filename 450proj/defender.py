
from pathlib import Path

base_dir = (Path(__file__).resolve().parent / "documents").resolve()

filename = input("Enter file name: ")

file_path = (base_dir / filename).resolve()

if not file_path.is_relative_to(base_dir):
    print("Access denied: Path traversal detected.")
else:
    try:
        print(file_path.read_text())
    except (OSError, UnicodeError):
        print("Unable to read file.")
