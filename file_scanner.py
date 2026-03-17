from pathlib import Path
from typing import List


class FileScanner:
    PROTECTED_FILE = "system_lock.dat"
    ALLOWED_EXTENSIONS = {".log", ".txt"}

    def __init__(self, input_dir: Path):
        self.input_dir = input_dir

    def scan(self) -> List[Path]:
        if not self.input_dir.exists():
            raise FileNotFoundError(
                f"输入目录不存在: {self.input_dir.absolute()}"
            )

        if not self.input_dir.is_dir():
            raise NotADirectoryError(
                f"输入路径不是目录: {self.input_dir.absolute()}"
            )

        log_files = []

        for item in self.input_dir.iterdir():
            if not item.is_file():
                continue

            if item.name == self.PROTECTED_FILE:
                continue

            if item.suffix.lower() in self.ALLOWED_EXTENSIONS:
                log_files.append(item)

        return sorted(log_files)

    def get_file_count(self) -> int:
        return len(self.scan())
