import unittest
from datetime import date, time
from src.constants import ReportType
from src.domain.models import AttendanceReport, AttendanceRow
from src.transformation.transformation_service import TransformationService
from src.transformation.type_a_transformation import TypeATransformationStrategy

class TestTransformationService(unittest.TestCase):
    def setUp(self) -> None:
        self.service = TransformationService()

    def test_type_a_transformation(self) -> None:
        row = AttendanceRow(
            employee_id="1001",
            employee_name="ישראל ישראלי",
            date=date(2026, 6, 1),
            check_in=time(8, 0),
            check_out=time(17, 0),
            total_hours=9.0,
            status="PRESENT"
        )
        report = AttendanceReport(
            report_id="REP-A-01",
            report_type=ReportType.TYPE_A,
            start_date=date(2026, 6, 1),
            end_date=date(2026, 6, 30),
            rows=[row]
        )
        transformed = self.service.transform(report)
        self.assertEqual(transformed.report_id, report.report_id)
        self.assertEqual(transformed.report_type, ReportType.TYPE_A)
        self.assertEqual(len(transformed.rows), 1)
        self.assertEqual(transformed.rows[0].total_hours, 8.5)
        self.assertEqual(transformed.summary, 8.5)
        self.assertEqual(transformed.rows[0].check_in, row.check_in)
        self.assertEqual(transformed.rows[0].date, row.date)
        # וידוא אימוטביליות (יצירת אובייקט חדש בזיכרון)
        self.assertIsNot(transformed, report)

    def test_type_a_transformation_rejects_check_out_not_later_than_check_in(self) -> None:
        row = AttendanceRow(
            employee_id="1001",
            employee_name="ישראל ישראלי",
            date=date(2026, 6, 1),
            check_in=time(17, 0),
            check_out=time(17, 0),
            total_hours=0.0,
            status="PRESENT"
        )
        report = AttendanceReport(
            report_id="REP-A-02",
            report_type=ReportType.TYPE_A,
            start_date=date(2026, 6, 1),
            end_date=date(2026, 6, 30),
            rows=[row]
        )

        with self.assertRaises(ValueError):
            TypeATransformationStrategy().transform(report)

    def test_type_b_transformation(self) -> None:
        row = AttendanceRow(
            employee_id="2001",
            employee_name="John Doe",
            date=date(2026, 6, 1),
            check_in=time(9, 0),
            check_out=time(18, 0),
            total_hours=9.0,
            status="PRESENT"
        )
        report = AttendanceReport(
            report_id="REP-B-01",
            report_type=ReportType.TYPE_B,
            start_date=date(2026, 6, 1),
            end_date=date(2026, 6, 30),
            rows=[row]
        )
        transformed = self.service.transform(report)
        self.assertEqual(transformed.report_id, report.report_id)
        self.assertEqual(transformed.report_type, ReportType.TYPE_B)
        self.assertIsNot(transformed, report)

if __name__ == "__main__":
    unittest.main()