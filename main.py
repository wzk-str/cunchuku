import sys
from pathlib import Path
from config_loader import ConfigLoader
from file_scanner import FileScanner
from log_processor import LogProcessor
from report_generator import ReportGenerator


def main():
    try:
        config_loader = ConfigLoader("settings.yaml")
        config = config_loader.load()
        
        print(f"Input directory: {config_loader.input_dir}")
        print(f"Output directory: {config_loader.output_dir}")
        print(f"Filter keywords: {config_loader.filter_keywords}")
        print()
        
        scanner = FileScanner(
            input_dir=config_loader.input_dir,
            file_extensions=config_loader.file_extensions,
            protected_files=config_loader.protected_files
        )
        
        target_files = scanner.scan()
        
        if not target_files:
            print("No log files found to process.")
            return 0
        
        print(f"Found {len(target_files)} file(s) to process:")
        for f in target_files:
            print(f"  - {f.name}")
        print()
        
        processor = LogProcessor(
            filter_keywords=config_loader.filter_keywords,
            output_dir=config_loader.output_dir
        )
        
        results = processor.process_files(target_files)
        
        report_generator = ReportGenerator()
        report_path = report_generator.generate(results)
        
        success_count = sum(1 for r in results if r.success)
        failed_count = sum(1 for r in results if not r.success)
        
        print(f"Processing complete!")
        print(f"  - Successful: {success_count}")
        print(f"  - Failed: {failed_count}")
        print(f"  - Report saved to: {report_path}")
        
        return 0 if failed_count == 0 else 1
    
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Configuration Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
