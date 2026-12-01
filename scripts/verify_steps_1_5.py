from src.parsing.classifier import ReportClassifier
from src.parsing.parser_factory import ParserFactory
from src.transformation.transformation_service import TransformationService
from src.constants import ReportType

def run_integration_verification() -> None:
    print("מתחיל בדיקת אינטגרציה מלאה מקצה לקצה עבור שלבים 1 עד 5...")
    
    classifier = ReportClassifier()
    factory = ParserFactory()
    transformation_service = TransformationService()

    # --- 1. בדיקת צינור מלא לדוח מסוג A ---
    print("\n--- בדיקת צינור מלא לדוח מסוג A ---")
    type_a_pages = [
        "דווח סוג א - דוח חודשי מרוכז",
        "Report ID: REP-A-500",
        "Employee ID | Name | Date | Check-In | Check-Out | Hours | Status",
        "1001 | ישראל ישראלי | 2026-06-01 | 08:00 | 17:00 | 8.0 | PRESENT"
    ]

    report_type_a = classifier.classify(type_a_pages)
    print(f"סוג הדוח זוהה בהצלחה: {report_type_a}")
    assert report_type_a == ReportType.TYPE_A, "שגיאה בסיווג דוח מסוג A"

    parser_a = factory.create_parser(report_type_a)
    raw_report_a = parser_a.parse("REP-A-500", type_a_pages)
    
    transformed_report_a = transformation_service.transform(raw_report_a)
    print(f"דוח A עובד ועבר טרנספורמציה בהצלחה - מזהה: {transformed_report_a.report_id}, שורות: {len(transformed_report_a.rows)}")
    
    assert transformed_report_a.report_id == "REP-A-500"
    assert transformed_report_a.report_type == ReportType.TYPE_A
    assert len(transformed_report_a.rows) == 1
    assert transformed_report_a is not raw_report_a  # וידוא אימוטביליות ויצירת מופע חדש

    # --- 2. בדיקת צינור מלא לדוח מסוג B ---
    print("\n--- בדיקת צינור מלא לדוח מסוג B ---")
    type_b_pages = [
        "דווח סוג ב - דוח יומי מפורט עם הפסקות ושעות נוספות",
        "Report ID: REP-B-600",
        "Employee ID | Name | Date | Check-In | Check-Out | Hours | Status | Break | Overtime",
        "2001 | John Doe | 2026-06-01 | 09:00 | 18:00 | 9.0 | PRESENT | 0.5 | 1.0"
    ]

    report_type_b = classifier.classify(type_b_pages)
    print(f"סוג הדוח זוהה בהצלחה: {report_type_b}")
    assert report_type_b == ReportType.TYPE_B, "שגיאה בסיווג דוח מסוג B"

    parser_b = factory.create_parser(report_type_b)
    raw_report_b = parser_b.parse("REP-B-600", type_b_pages)
    
    transformed_report_b = transformation_service.transform(raw_report_b)
    print(f"דוח B עובד ועבר טרנספורמציה בהצלחה - מזהה: {transformed_report_b.report_id}, שורות: {len(transformed_report_b.rows)}")
    
    assert transformed_report_b.report_id == "REP-B-600"
    assert transformed_report_b.report_type == ReportType.TYPE_B
    assert len(transformed_report_b.rows) == 1
    assert transformed_report_b is not raw_report_b  # וידוא אימוטביליות ויצירת מופע חדש

    print("\nכל בדיקות האינטגרציה לשלבים 1 עד 5 עברו בהצלחה מלאה!")

if __name__ == "__main__":
    run_integration_verification()