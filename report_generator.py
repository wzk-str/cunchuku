from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any


class ReportGenerator:
    def __init__(self, report_path: str = "summary_report.md"):
        self.report_path = Path(report_path)

    def generate_report(self, file_results: List[Dict[str, Any]]) -> str:
        total_files = len(file_results)
        successful = sum(1 for r in file_results if r["stats"]["success"])
        failed = total_files - successful
        total_lines = sum(r["stats"]["total_lines"] for r in file_results)
        total_filtered = sum(r["stats"]["filtered_lines"] for r in file_results)
        total_kept = sum(r["stats"]["kept_lines"] for r in file_results)

        content = "# 日志处理统计报告\n\n"
        content += f"**处理时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        content += f"**总处理文件数**: {total_files}\n\n"

        content += "## 统计摘要\n\n"
        content += "| 统计项 | 数量 |\n"
        content += "|--------|------|\n"
        content += f"| 总文件数 | {total_files} |\n"
        content += f"| 成功处理 | {successful} |\n"
        content += f"| 处理失败 | {failed} |\n"
        content += f"| 总行数 | {total_lines} |\n"
        content += f"| 过滤行数 | {total_filtered} |\n"
        content += f"| 保留行数 | {total_kept} |\n\n"

        content += "## 文件详情\n\n"
        for result in file_results:
            status = "✅ 成功" if result["stats"]["success"] else "❌ 失败"
            content += f"### {result['file']}\n"
            content += f"- **状态**: {status}\n"
            content += f"- **总行数**: {result['stats']['total_lines']}\n"
            content += f"- **过滤行数**: {result['stats']['filtered_lines']}\n"
            content += f"- **保留行数**: {result['stats']['kept_lines']}\n"
            if result["stats"]["error"]:
                content += f"- **错误信息**: {result['stats']['error']}\n"
            content += "\n"

        with open(self.report_path, "w", encoding="utf-8") as f:
            f.write(content)

        return str(self.report_path)
