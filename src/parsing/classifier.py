from typing import List
from src.constants import ReportType

class ReportClassifier:
    """מסווג דוחות נוכחות מתוך טקסט OCR גולמי לסוג A או סוג B."""

    def classify(self, text_pages: List[str]) -> ReportType:
        full_text = "\n".join(text_pages).lower()

        type_a_indicators = ["דווח סוג א", "type a", "דוח חודשי מרוכז"]
        type_b_indicators = ["דווח סוג ב", "type b", "דוח יומי מפורט"]

        score_a = sum(1 for indicator in type_a_indicators if indicator in full_text)
        score_b = sum(1 for indicator in type_b_indicators if indicator in full_text)

        if score_b > score_a:
            return ReportType.TYPE_B

        return ReportType.TYPE_A