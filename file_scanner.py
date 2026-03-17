from pathlib import Path
from typing import List


class FileScanner:
    PROTECTED_FILE = "system_lock.dat"
    ALLOWED_EXTENSIONS = {".log", ".txt"}

    def __init__(self, input_dir: str = "./logs/raw_data/"):
        self.input_path = Path(input_dir)

    def validate_input_dir(self) -> None:
        if not self.input_path.exists():
            raise FileNotFoundError(f"Input directory not found: {self.input_path}")
        if not self.input_path.is_dir():
            raise NotADirectoryError(f"Not a directory: {self.input_path}")

    def scan_files(self) -> List[Path]:
        self.validate_input_dir()
        matched_files = []

        for file_path in self.input_path.iterdir():
            if not file_path.is_file():
                continue

            if file_path.name == self.PROTECTED_FILE:
                continue

            if file_path.suffix.lower() not in self.ALLOWED_EXTENSIONS:
                continue

            matched_files.append(file_path)

        return matched_files
