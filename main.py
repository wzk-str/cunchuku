#!/usr/bin/env python3
from pathlib import Path
import sys

from config_loader import ConfigLoader
from file_scanner import FileScanner
from log_processor import LogProcessor
from report_generator import ReportGenerator


def main():
    try:
        config_loader = ConfigLoader()
        config = config_loader.load()
        print(f"✅ 配置文件加载成功: {config_loader.config_path.absolute()}")

        input_dir = config_loader.get_input_dir()
        output_dir = config_loader.get_output_dir()

        scanner = FileScanner(input_dir)
        log_files = scanner.scan()
        print(f"📁 发现 {len(log_files)} 个日志文件待处理")

        if not log_files:
            print("⚠️ 没有找到需要处理的日志文件")
            return 0

        filter_keywords = config_loader.get_filter_keywords()
        processor = LogProcessor(filter_keywords, output_dir)
        results = processor.process_files(log_files)

        success_count = sum(1 for r in results if r.success)
        print(f"✅ 成功处理: {success_count}/{len(results)} 个文件")

        report_generator = ReportGenerator()
        report_path = report_generator.generate(results)
        print(f"📄 报告已生成: {report_path.absolute()}")

        return 0

    except FileNotFoundError as e:
        print(f"❌ 错误: {e}")
        return 1
    except Exception as e:
        print(f"❌ 运行时错误: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
