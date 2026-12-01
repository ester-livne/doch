from typing import List
import pytesseract
from pdf2image import convert_from_path
from src.constants import DEFAULT_TESSERACT_LANG, DEFAULT_IMAGE_DPI

class OCRService:
    def __init__(self, lang: str = DEFAULT_TESSERACT_LANG, dpi: int = DEFAULT_IMAGE_DPI) -> None:
        self.lang = lang
        self.dpi = dpi

    def extract_text_from_pdf(self, pdf_path: str) -> List[str]:
        """ממיר עמודי PDF לתמונות ומחלץ טקסט באמצעות Tesseract OCR."""
        images = convert_from_path(pdf_path, dpi=self.dpi)
        extracted_texts = []
        for image in images:
            raw_text = pytesseract.image_to_string(image, lang=self.lang)
            cleaned_text = self._clean_ocr_artifacts(raw_text)
            extracted_texts.append(cleaned_text)
        return extracted_texts

    def _clean_ocr_artifacts(self, text: str) -> str:
        """מנקה שגיאות סריקה נפוצות כגון הופעת '|' במקום הספרה '1' בהקשרים נומריים."""
        cleaned = text.replace('|', '1')
        return cleaned