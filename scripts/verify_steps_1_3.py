from src.parsing.classifier import ReportClassifier
from src.parsing.parser_factory import ParserFactory
from src.constants import ReportType

def run_integration_verification() -> None:
    print("מתחיל בדיקת אינטגרציה מלאה לשלבים 1 עד 3...")
    
    # 1. סימולציית נתונים גולמיים מפלט OCR
    sample_text_pages = [
        "דווח סוג א - דוח חודשי מרוכז",
        "Report ID: REP-A-999",
        "Employee ID | Name | Date | Check-In | Check-Out | Hours | Status",
        "1001 | ישראל ישראלי | 2026-06-01 | 08:00 | 17:00 | 8.0 | PRESENT"
    ]

    # 2. סיווג הדו"ח (Classifier)
    classifier = ReportClassifier()
    report_type = classifier.classify(sample_text_pages)
    print(f"הדוח זוהה בהצלחה כסוג: {report_type}")
    assert report_type == ReportType.TYPE_A, "שגיאה בסיווג סוג הדוח"

    # 3. יצירת הפרסר דרך ה-Factory
    factory = ParserFactory()
    parser = factory.create_parser(report_type)
    print(f"הפרסר נוצר בהצלחה דרך ה-Factory עבור סוג: {report_type}")

    # 4. הרצת תהליך הניתוח המלא (Template Method)
    report = parser.parse("REP-A-999", sample_text_pages)
    
    print(f"הדוח פוענח בהצלחה! מזהה דוח: {report.report_id}, מספר רשומות: {len(report.rows)}")
    assert report.report_id == "REP-A-999"
    assert len(report.rows) == 1
    assert report.rows[0].employee_id == "1001"
    assert report.rows[0].employee_name == "ישראל ישראלי"

    print("אינטגרציית שלבים 1-3 עברה בהצלחה מלאה!")

if __name__ == "__main__":
    run_integration_verification()