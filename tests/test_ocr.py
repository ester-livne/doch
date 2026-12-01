import unittest
from unittest.mock import patch, MagicMock
from src.parsing.ocr import OCRService

class TestOCRService(unittest.TestCase):
    @patch('src.parsing.ocr.convert_from_path')
    @patch('src.parsing.ocr.pytesseract.image_to_string')
    def test_extract_text_from_pdf(self, mock_image_to_string, mock_convert_from_path):
        mock_convert_from_path.return_value = [MagicMock()]
        mock_image_to_string.return_value = "Employee: 12345 | Check-In: 08:|5"

        service = OCRService()
        texts = service.extract_text_from_pdf("dummy.pdf")

        self.assertEqual(len(texts), 1)
        self.assertIn("08:15", texts[0])
        self.assertNotIn("08:|5", texts[0])

if __name__ == '__main__':
    unittest.main()