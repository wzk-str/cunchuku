from pathlib import Path
from typing import List, Dict, Any


class LogProcessor:
    def __init__(self, filter_keywords: List[str], output_dir: str = "./logs/archived_clean/"):
        self.filter_keywords = filter_keywords
        self.output_path = Path(output_dir)

    def ensure_output_dir(self) -> None:
        self.output_path.mkdir(parents=True, exist_ok=True)

    def should_filter_line(self, line: str) -> bool:
        for keyword in self.filter_keywords:
            if keyword in line:
                return True
        return False

    def process_file(self, file_path: Path) -> Dict[str, Any]:
        stats = {
            "total_lines": 0,
            "filtered_lines": 0,
            "kept_lines": 0,
            "success": False,
            "error": None
        }

        try:
            cleaned_lines = []
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    stats["total_lines"] += 1
                    stripped_line = line.strip()
                    
                    if self.should_filter_line(stripped_line):
                        stats["filtered_lines"] += 1
                        continue
                    
                    cleaned_lines.append(stripped_line)
                    stats["kept_lines"] += 1

            self.ensure_output_dir()
            output_file = self.output_path / (file_path.name + ".cleaned")
            
            with open(output_file, "w", encoding="utf-8") as f:
                for line in cleaned_lines:
                    f.write(line + "\n")

            stats["success"] = True
        except Exception as e:
            stats["error"] = str(e)

        return stats
