import os
import unittest
from datetime import date, time
from src.constants import ReportType
from src.domain.models import AttendanceReport, AttendanceRow
from src.generation.renderer_service import RendererService

class TestRendererService(unittest.TestCase):
    def setUp(self) -> None:
        self.service = RendererService()
        self.output_path = "test_output_report.html"

    def tearDown(self) -> None:
        if os.path.exists(self.output_path):
            os.remove(self.output_path)

    def test_html_render(self) -> None:
        row = AttendanceRow(
            employee_id="1001",
            employee_name="ישראל ישראלי",
            date=date(2026, 6, 1),
            check_in=time(8, 0),
            check_out=time(17, 0),
            total_hours=9.0,
            status="PRESENT"
        )
        second_row = AttendanceRow(
            employee_id="1002",
            employee_name="עובדת נוספת",
            date=date(2026, 6, 2),
            check_in=time(9, 0),
            check_out=time(16, 30),
            total_hours=7.5,
            status="PRESENT"
        )
        report = AttendanceReport(
            report_id="REP-TEST-01",
            report_type=ReportType.TYPE_A,
            start_date=date(2026, 6, 1),
            end_date=date(2026, 6, 30),
            rows=[row, second_row]
        )

        result_path = self.service.generate(report, self.output_path)
        self.assertTrue(os.path.exists(result_path))
        
        with open(result_path, "r", encoding="utf-8") as f:
            content = f.read()
            self.assertIn("REP-TEST-01", content)
            self.assertIn("ישראל ישראלי", content)
            self.assertIn("1001", content)
            self.assertIn("סך שעות עבודה", content)
            self.assertIn("16.50", content)

if __name__ == "__main__":
    unittest.main()