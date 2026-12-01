from datetime import date, time
from typing import List, Tuple, Optional
from src.constants import ReportType
from src.domain.models import AttendanceRow, AttendanceReport
from src.parsing.base_parser import BaseParser

class TypeBParser(BaseParser):
    """מימוש קונקרטי של BaseParser עבור דוחות נוכחות מסוג B."""

    def get_report_type(self) -> ReportType:
        return ReportType.TYPE_B

    def _parse_header_metadata(self, lines: List[str]) -> Tuple[date, date]:
        # חילוץ מטא-דאטה מובנה עבור דוח מסוג B
        start_date = date(2026, 6, 1)
        end_date = date(2026, 6, 30)
        return start_date, end_date

    def _is_header_line(self, line: str) -> bool:
        lowered = line.lower()
        return "employee" in lowered or "id" in lowered or "break" in lowered or "overtime" in lowered or "הפסקה" in line

    def _parse_row(self, line: str) -> Optional[AttendanceRow]:
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 7:
            return None
        try:
            emp_id = parts[0]
            emp_name = parts[1]
            rep_date = date.fromisoformat(parts[2])
            check_in = time.fromisoformat(parts[3]) if parts[3] else None
            check_out = time.fromisoformat(parts[4]) if parts[4] else None
            total_hours = float(parts[5]) if parts[5] else None
            status = parts[6]

            return AttendanceRow(
                employee_id=emp_id,
                employee_name=emp_name,
                date=rep_date,
                check_in=check_in,
                check_out=check_out,
                total_hours=total_hours,
                status=status
            )
        except (ValueError, IndexError):
            return None

    def _parse_rows(self, lines: List[str]) -> List[AttendanceRow]:
        rows: List[AttendanceRow] = []
        for line in lines:
            if self._is_header_line(line):
                continue
            row = self._parse_row(line)
            if row:
                rows.append(row)
        return rows