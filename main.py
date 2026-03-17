import argparse
import sys
from pathlib import Path

from config_loader import ConfigLoader
from file_scanner import FileScanner
from log_processor import LogProcessor
from report_generator import ReportGenerator


def main():
    parser = argparse.ArgumentParser(description="本地多格式日志清洗与归档工具")
    parser.add_argument(
        "--config",
        type=str,
        default="settings.yaml",
        help="配置文件路径 (默认: settings.yaml)"
    )
    args = parser.parse_args()

    try:
        print("正在加载配置...")
        config_loader = ConfigLoader(args.config)
        config = config_loader.load_config()
        filter_keywords = config_loader.get_filter_keywords()
        print(f"过滤关键词: {filter_keywords}")

        print("\n正在扫描日志文件...")
        scanner = FileScanner("./logs/raw_data/")
        files = scanner.scan_files()
        print(f"找到 {len(files)} 个日志文件")

        print("\n开始处理日志文件...")
        processor = LogProcessor(filter_keywords, "./logs/archived_clean/")
        file_results = []

        for file_path in files:
            print(f"处理中: {file_path.name}")
            stats = processor.process_file(file_path)
            file_results.append({
                "file": file_path.name,
                "stats": stats
            })

        print("\n正在生成报告...")
        reporter = ReportGenerator()
        report_path = reporter.generate_report(file_results)
        print(f"报告已生成: {report_path}")

        print("\n处理完成!")

    except FileNotFoundError as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"未知错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
