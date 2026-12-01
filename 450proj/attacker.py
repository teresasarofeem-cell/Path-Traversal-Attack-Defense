
from pathlib import Path

base_dir = Path(__file__).resolve().parent / "documents"

filename = input("Enter file name: ")

file_path = base_dir / filename

try:
    print(file_path.read_text())
except (OSError, UnicodeError):
    print("Unable to read file.")
