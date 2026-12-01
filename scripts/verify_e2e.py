import os
from src.parsing.classifier import ReportClassifier
from src.parsing.parser_factory import ParserFactory
from src.transformation.transformation_service import TransformationService
from src.generation.renderer_service import RendererService
from src.constants import ReportType

def run_e2e_verification() -> None:
    print("מתחיל בדיקת אימות קצה-לקצה (E2E) למערכת עיבוד דוחות הנוכחות...")
    
    classifier = ReportClassifier()
    factory = ParserFactory()
    transformation_service = TransformationService()
    renderer_service = RendererService()

    # --- 1. צינור מלא לדוח מסוג A ---
    print("\n--- מריץ צינור E2E עבור דוח מסוג A ---")
    type_a_pages = [
        "דווח סוג א - דוח חודשי מרוכז",
        "Report ID: REP-A-E2E-001",
        "Employee ID | Name | Date | Check-In | Check-Out | Hours | Status",
        "1001 | ישראל ישראלי | 2026-06-01 | 08:00 | 17:00 | 8.0 | PRESENT"
    ]
    
    report_type_a = classifier.classify(type_a_pages)
    assert report_type_a == ReportType.TYPE_A, "סיווג דוח A נכשל"
    
    parser_a = factory.create_parser(report_type_a)
    raw_report_a = parser_a.parse("REP-A-E2E-001", type_a_pages)
    
    transformed_report_a = transformation_service.transform(raw_report_a)
    
    output_path_a = "output_type_a.html"
    result_path_a = renderer_service.generate(transformed_report_a, output_path_a)
    
    assert os.path.exists(result_path_a), "קובץ הפלט מסוג A לא נוצר"
    print(ፈ := f"דוח A הופק בהצלחה בנתיב: {result_path_a}")

    # --- 2. צינור מלא לדוח מסוג B ---
    print("\n--- מריץ צינור E2E עבור דוח מסוג B ---")
    type_b_pages = [
        "דווח סוג ב - דוח יומי מפורט עם הפסקות ושעות נוספות",
        "Report ID: REP-B-E2E-002",
        "Employee ID | Name | Date | Check-In | Check-Out | Hours | Status | Break | Overtime",
        "2001 | John Doe | 2026-06-01 | 09:00 | 18:00 | 9.0 | PRESENT | 0.5 | 1.0"
    ]
    
    report_type_b = classifier.classify(type_b_pages)
    assert report_type_b == ReportType.TYPE_B, "סיווג דוח B נכשל"
    
    parser_b = factory.create_parser(report_type_b)
    raw_report_b = parser_b.parse("REP-B-E2E-002", type_b_pages)
    
    transformed_report_b = transformation_service.transform(raw_report_b)
    
    output_path_b = "output_type_b.html"
    result_path_b = renderer_service.generate(transformed_report_b, output_path_b)
    
    assert os.path.exists(result_path_b), "קובץ הפלט מסוג B לא נוצר"
    print(f"דוח B הופק בהצלחה בנתיב: {result_path_b}")

    # ניקוי קבצי זמניים לבדיקה
    for path in [output_path_a, output_path_b]:
        if os.path.exists(path):
            os.remove(path)

    print("\nבדיקת אימות קצה-לקצה (E2E) הושלמה בהצלחה מלאה לכל סוגי הדוחות!")

if __name__ == "__main__":
    run_e2e_verification()