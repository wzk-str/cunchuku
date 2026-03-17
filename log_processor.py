from pathlib import Path
from typing import List, Tuple
from dataclasses import dataclass


@dataclass
class ProcessingResult:
    source_file: Path
    output_file: Path
    total_lines: int
    filtered_lines: int
    success: bool
    error_message: str = ""


class LogProcessor:
    def __init__(self, filter_keywords: List[str], output_dir: Path):
        self.filter_keywords = [kw.upper() for kw in filter_keywords]
        self.output_dir = output_dir

    def process_file(self, input_file: Path) -> ProcessingResult:
        output_filename = input_file.name + ".cleaned"
        output_file = self.output_dir / output_filename

        try:
            with open(input_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
        except Exception as e:
            return ProcessingResult(
                source_file=input_file,
                output_file=output_file,
                total_lines=0,
                filtered_lines=0,
                success=False,
                error_message=str(e)
            )

        cleaned_lines = []
        filtered_count = 0

        for line in lines:
            stripped_line = line.strip()

            if not stripped_line:
                continue

            should_filter = False
            upper_line = stripped_line.upper()
            for keyword in self.filter_keywords:
                if keyword in upper_line:
                    should_filter = True
                    break

            if should_filter:
                filtered_count += 1
            else:
                cleaned_lines.append(stripped_line)

        try:
            self.output_dir.mkdir(parents=True, exist_ok=True)
            with open(output_file, "w", encoding="utf-8") as f:
                f.write("\n".join(cleaned_lines))
                if cleaned_lines:
                    f.write("\n")
        except Exception as e:
            return ProcessingResult(
                source_file=input_file,
                output_file=output_file,
                total_lines=len(lines),
                filtered_lines=filtered_count,
                success=False,
                error_message=str(e)
            )

        return ProcessingResult(
            source_file=input_file,
            output_file=output_file,
            total_lines=len(lines),
            filtered_lines=filtered_count,
            success=True
        )

    def process_files(self, input_files: List[Path]) -> List[ProcessingResult]:
        results = []
        for input_file in input_files:
            result = self.process_file(input_file)
            results.append(result)
        return results
