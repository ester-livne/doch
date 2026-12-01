from enum import Enum

class ReportType(str, Enum):
    MONTHLY = "MONTHLY"
    WEEKLY = "WEEKLY"
    DAILY = "DAILY"
    TYPE_A = "TYPE_A"
    TYPE_B = "TYPE_B"

# OCR Configurations
DEFAULT_TESSERACT_LANG = "heb+eng"
DEFAULT_IMAGE_DPI = 300