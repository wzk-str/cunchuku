from pathlib import Path
from typing import List
from datetime import datetime

from log_processor import ProcessingResult


class ReportGenerator:
    def __init__(self, output_path: Path = None):
        if output_path is None:
            output_path = Path("summary_report.md")
        self.output_path = output_path

    def generate(self, results: List[ProcessingResult]) -> Path:
        success_count = sum(1 for r in results if r.success)
        failed_count = sum(1 for r in results if not r.success)
        skipped_count = 0

        total_lines = sum(r.total_lines for r in results)
        total_filtered = sum(r.filtered_lines for r in results)

        lines = []
        lines.append("# 日志清洗处理报告\n")
        lines.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        lines.append("---\n")

        lines.append("## 统计摘要\n")
        lines.append(f"- **处理文件总数**: {len(results)}")
        lines.append(f"- **成功**: {success_count}")
        lines.append(f"- **失败**: {failed_count}")
        lines.append(f"- **跳过**: {skipped_count}")
        lines.append(f"- **原始总行数**: {total_lines}")
        lines.append(f"- **过滤行数**: {total_filtered}\n")

        lines.append("## 详细统计表格\n")
        lines.append("| 文件名 | 状态 | 总行数 | 过滤行数 | 输出文件 |")
        lines.append("|--------|------|--------|----------|----------|")

        for result in results:
            status = "✅ 成功" if result.success else "❌ 失败"
            filename = result.source_file.name
            output_name = result.output_file.name if result.success else "-"
            lines.append(
                f"| {filename} | {status} | {result.total_lines} | {result.filtered_lines} | {output_name} |"
            )

        if failed_count > 0:
            lines.append("\n## 错误详情\n")
            for result in results:
                if not result.success:
                    lines.append(f"- **{result.source_file.name}**: {result.error_message}")

        with open(self.output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        return self.output_path
