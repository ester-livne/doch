import unittest
from datetime import date, time
from src.constants import ReportType
from src.parsing.type_b_parser import TypeBParser

class TestTypeBParser(unittest.TestCase):
    def setUp(self) -> None:
        self.parser = TypeBParser()

    def test_parse_valid_type_b_report(self) -> None:
        lines = [
            "Report ID: REP-B-001",
            "Employee ID | Name | Date | Check-In | Check-Out | Hours | Status | Break | Overtime",
            "2001 | John Doe | 2026-06-01 | 09:00 | 18:00 | 9.0 | PRESENT | 0.5 | 1.0"
        ]
        report = self.parser.parse("REP-B-001", lines)

        self.assertEqual(report.report_id, "REP-B-001")
        self.assertEqual(report.report_type, ReportType.TYPE_B)
        self.assertEqual(len(report.rows), 1)
        
        row = report.rows[0]
        self.assertEqual(row.employee_id, "2001")
        self.assertEqual(row.employee_name, "John Doe")
        self.assertEqual(row.date, date(2026, 6, 1))
        self.assertEqual(row.check_in, time(9, 0))
        self.assertEqual(row.check_out, time(18, 0))
        self.assertEqual(row.total_hours, 9.0)
        self.assertEqual(row.status, "PRESENT")

if __name__ == "__main__":
    unittest.main()