from datetime import date, time
from src.constants import ReportType
from src.domain.models import AttendanceRow, AttendanceReport
from src.parsing.ocr import OCRService

def verify_pipeline() -> None:
    print("מתחיל תהליך אימות שלב 1...")

    # 1. אימות שימוש בקבועים ומודלי דומיין
    row = AttendanceRow(
        employee_id="10023",
        employee_name="ישראל ישראלי",
        date=date(2026, 6, 1),
        check_in=time(8, 30),
        check_out=time(17, 0),
        total_hours=8.5,
        status="PRESENT"
    )
    
    report = AttendanceReport(
        report_id="REP-2026-06",
        report_type=ReportType.MONTHLY,
        start_date=date(2026, 6, 1),
        end_date=date(2026, 6, 30),
        rows=[row]
    )

    print(f"מודל הדומיין אומת בהצלחה: דוח מסוג {report.report_type} עם רשומה אחת.")

    # 2. אימות שירות ה-OCR וניקוי ארטיפקטים
    ocr_service = OCRService()
    raw_sample = "Employee: 12345 | Check-In: 08:|5 | Status: PRESENT"
    cleaned = ocr_service._clean_ocr_artifacts(raw_sample)
    
    assert "08:15" in cleaned, "כשל בניקוי ארטיפקטים של OCR (התו '|' לא הוחלף ב-'1')"
    print(f"ניקוי ארטיפקטים של OCR עבר בהצלחה. טקסט מנוקה: {cleaned}")

    print("אימות שלב 1 הסתיים בהצלחה מלאה!")

if __name__ == "__main__":
    verify_pipeline()