from pathlib import Path
from typing import List, Set


class FileScanner:
    PROTECTED_FILE_NAME = "system_lock.dat"
    
    def __init__(self, input_dir: Path, file_extensions: List[str], protected_files: List[str]):
        self._input_dir = input_dir
        self._file_extensions = set(ext.lower() for ext in file_extensions)
        self._protected_files = set(protected_files)
    
    def scan(self) -> List[Path]:
        if not self._input_dir.exists():
            raise FileNotFoundError(
                f"Input directory '{self._input_dir}' does not exist. "
                "Please create the directory and add log files."
            )
        
        if not self._input_dir.is_dir():
            raise NotADirectoryError(f"'{self._input_dir}' is not a directory")
        
        target_files = []
        
        for file_path in self._input_dir.iterdir():
            if self._should_process_file(file_path):
                target_files.append(file_path)
        
        return sorted(target_files)
    
    def _should_process_file(self, file_path: Path) -> bool:
        if not file_path.is_file():
            return False
        
        if file_path.name in self._protected_files:
            return False
        
        file_ext = file_path.suffix.lower()
        return file_ext in self._file_extensions
    
    def get_relative_path(self, file_path: Path) -> Path:
        return file_path.relative_to(self._input_dir)
