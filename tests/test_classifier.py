import unittest
from src.constants import ReportType
from src.parsing.classifier import ReportClassifier

class TestReportClassifier(unittest.TestCase):
    def setUp(self) -> None:
        self.classifier = ReportClassifier()

    def test_classify_type_a(self) -> None:
        text_pages = ["דווח סוג א", "נתוני עובדים לחודש יוני"]
        result = self.classifier.classify(text_pages)
        self.assertEqual(result, ReportType.TYPE_A)

    def test_classify_type_b(self) -> None:
        text_pages = ["דווח סוג ב", "דוח יומי מפורט"]
        result = self.classifier.classify(text_pages)
        self.assertEqual(result, ReportType.TYPE_B)

if __name__ == "__main__":
    unittest.main()