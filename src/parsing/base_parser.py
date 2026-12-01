from abc import ABC, abstractmethod
from typing import List
from src.domain.models import AttendanceReport, AttendanceRow
from src.constants import ReportType

class BaseParser(ABC):
    """מחלקת בסיס אבסטרטית לניתוח דוחות תוך מימוש Template Method."""

    def parse(self, report_id: str, text_pages: List[str]) -> AttendanceReport:
        combined_text = "\n".join(text_pages)
        cleaned_lines = self._clean_and_split(combined_text)
        filtered_lines = self._filter_headers_and_footers(cleaned_lines)
        
        start_date, end_date = self._parse_header_metadata(filtered_lines)
        rows = self._parse_rows(filtered_lines)
        
        return AttendanceReport(
            report_id=report_id,
            report_type=self.get_report_type(),
            start_date=start_date,
            end_date=end_date,
            rows=rows
        )

    def _clean_and_split(self, text: str) -> List[str]:
        lines = text.splitlines()
        return [line.strip() for line in lines if line.strip()]

    def _filter_headers_and_footers(self, lines: List[str]) -> List[str]:
        return [line for line in lines if not line.startswith("---")]

    @abstractmethod
    def get_report_type(self) -> ReportType:
        pass

    @abstractmethod
    def _parse_header_metadata(self, lines: List[str]):
        pass

    @abstractmethod
    def _parse_rows(self, lines: List[str]) -> List[AttendanceRow]:
        pass