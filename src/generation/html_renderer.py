import os
from src.domain.models import AttendanceReport
from src.generation.base_renderer import BaseRenderer

class HtmlRenderer(BaseRenderer):
    """Concrete renderer generating clean HTML representations with RTL support for Hebrew."""

    def render(self, report: AttendanceReport, output_path: str) -> str:
        html_content = self._generate_html(report)
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        return output_path

    def _generate_html(self, report: AttendanceReport) -> str:
        rows_html = ""
        for row in report.rows:
            rows_html += f"""
            <tr>
                <td>{row.employee_id}</td>
                <td>{row.employee_name}</td>
                <td>{row.date}</td>
                <td>{row.check_in if row.check_in else '-'}</td>
                <td>{row.check_out if row.check_out else '-'}</td>
                <td>{row.total_hours if row.total_hours is not None else '-'}</td>
                <td>{row.status}</td>
            </tr>
            """

        return f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>דוח נוכחות - {report.report_id}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; direction: rtl; text-align: right; }}
        h1 {{ color: #333; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: right; }}
        th {{ background-color: #f2f2f2; }}
    </style>
</head>
<body>
    <h1>דוח נוכחות: {report.report_id}</h1>
    <p><strong>סוג דוח:</strong> {report.report_type.value}</p>
    <p><strong>טווח תאריכים:</strong> {report.start_date} עד {report.end_date}</p>
    <p><strong>סך שעות עבודה:</strong> {report.summary:.2f}</p>
    <table>
        <thead>
            <tr>
                <th>מזהה עובד</th>
                <th>שם עובד</th>
                <th>תאריך</th>
                <th>כניסה</th>
                <th>יציאה</th>
                <th>סך שעות</th>
                <th>סטטוס</th>
            </tr>
        </thead>
        <tbody>
            {rows_html}
        </tbody>
    </table>
</body>
</html>
"""