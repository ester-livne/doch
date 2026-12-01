from typing import Dict, Type
from src.constants import ReportType
from src.parsing.base_parser import BaseParser
from src.parsing.type_a_parser import TypeAParser
from src.parsing.type_b_parser import TypeBParser

class ParserFactory:
    """מפעל ליצירת פרסרים בהתאם לסוג הדוח ללא שימוש בתנאים מורכבים (Factory Method)."""

    def __init__(self) -> None:
        self._registry: Dict[ReportType, Type[BaseParser]] = {}
        self.register_parser(ReportType.TYPE_A, TypeAParser)
        self.register_parser(ReportType.TYPE_B, TypeBParser)

    def register_parser(self, report_type: ReportType, parser_class: Type[BaseParser]) -> None:
        self._registry[report_type] = parser_class

    def create_parser(self, report_type: ReportType) -> BaseParser:
        parser_class = self._registry.get(report_type)
        if not parser_class:
            raise ValueError(f"לא נמצא פרסר רשום עבור סוג הדו\"ח: {report_type}")
        return parser_class()