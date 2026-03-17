from pathlib import Path
from typing import List, Tuple, Dict, Any
from dataclasses import dataclass


@dataclass
class ProcessingResult:
    source_file: Path
    output_file: Path
    total_lines: int
    filtered_lines: int
    output_lines: int
    success: bool
    error_message: str = ""


class LogProcessor:
    def __init__(self, filter_keywords: List[str], output_dir: Path):
        self._filter_keywords = [kw.upper() for kw in filter_keywords]
        self._output_dir = output_dir
    
    def ensure_output_dir(self) -> None:
        if not self._output_dir.exists():
            self._output_dir.mkdir(parents=True, exist_ok=True)
    
    def process_file(self, input_file: Path) -> ProcessingResult:
        output_file = self._output_dir / f"{input_file.name}.cleaned"
        
        try:
            total_lines = 0
            filtered_lines = 0
            output_lines = 0
            
            cleaned_content = []
            
            with open(input_file, 'r', encoding='utf-8', errors='replace') as f:
                for line in f:
                    total_lines += 1
                    stripped_line = line.strip()
                    
                    if self._should_filter(stripped_line):
                        filtered_lines += 1
                        continue
                    
                    cleaned_content.append(stripped_line)
                    output_lines += 1
            
            with open(output_file, 'w', encoding='utf-8') as f:
                for line in cleaned_content:
                    f.write(line + '\n')
            
            return ProcessingResult(
                source_file=input_file,
                output_file=output_file,
                total_lines=total_lines,
                filtered_lines=filtered_lines,
                output_lines=output_lines,
                success=True
            )
        
        except Exception as e:
            return ProcessingResult(
                source_file=input_file,
                output_file=output_file,
                total_lines=0,
                filtered_lines=0,
                output_lines=0,
                success=False,
                error_message=str(e)
            )
    
    def _should_filter(self, line: str) -> bool:
        if not line:
            return True
        
        line_upper = line.upper()
        for keyword in self._filter_keywords:
            if keyword in line_upper:
                return True
        
        return False
    
    def process_files(self, input_files: List[Path]) -> List[ProcessingResult]:
        self.ensure_output_dir()
        results = []
        
        for file_path in input_files:
            result = self.process_file(file_path)
            results.append(result)
        
        return results
