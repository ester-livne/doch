import unittest
from datetime import date, time
from src.constants import ReportType
from src.parsing.type_a_parser import TypeAParser

class TestTypeAParser(unittest.TestCase):
    def setUp(self) -> None:
        self.parser = TypeAParser()

    def test_parse_valid_type_a_report(self) -> None:
        lines = [
            "Report ID: REP-A-001",
            "Employee ID | Name | Date | Check-In | Check-Out | Hours | Status",
            "1001 | ישראל ישראלי | 2026-06-01 | 08:00 | 17:00 | 8.0 | PRESENT"
        ]
        report = self.parser.parse("REP-A-001", lines)

        self.assertEqual(report.report_id, "REP-A-001")
        self.assertEqual(report.report_type, ReportType.TYPE_A)
        self.assertEqual(len(report.rows), 1)
        
        row = report.rows[0]
        self.assertEqual(row.employee_id, "1001")
        self.assertEqual(row.employee_name, "ישראל ישראלי")
        self.assertEqual(row.date, date(2026, 6, 1))
        self.assertEqual(row.check_in, time(8, 0))
        self.assertEqual(row.check_out, time(17, 0))
        self.assertEqual(row.total_hours, 8.0)
        self.assertEqual(row.status, "PRESENT")

if __name__ == "__main__":
    unittest.main()