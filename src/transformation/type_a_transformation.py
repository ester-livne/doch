from dataclasses import replace
from datetime import datetime, timedelta
from src.domain.models import AttendanceRow, AttendanceReport
from src.transformation.base_transformation import BaseTransformationStrategy

class TypeATransformationStrategy(BaseTransformationStrategy):
    """
    Concrete transformation strategy for Type A reports.
    Applies business rules: shifts entry/exit times safely, ensures exit > entry,
    and recomputes total hours dynamically.
    """
    def transform_row(self, row: AttendanceRow, rules: dict | None = None, seed: int = 42) -> AttendanceRow:
        if row.check_in is None or row.check_out is None:
            return row

        if row.check_out <= row.check_in:
            raise ValueError("שעת היציאה חייבת להיות מאוחרת משעת הכניסה")

        rules = rules or {}
        entry_dt = datetime.combine(row.date, row.check_in)
        exit_dt = datetime.combine(row.date, row.check_out)
        shift_minutes = rules.get("shift_minutes", 0)
        new_entry_dt = entry_dt + timedelta(minutes=shift_minutes)
        new_exit_dt = exit_dt + timedelta(minutes=shift_minutes)

        break_minutes = row.breake if row.breake is not None else rules.get("break_minutes", 30)
        break_duration = timedelta(minutes=max(0, break_minutes))
        total_duration = (new_exit_dt - new_entry_dt) - break_duration
        if total_duration.total_seconds() < 0:
            total_duration = timedelta(0)

        return replace(
            row,
            check_in=new_entry_dt.time(),
            check_out=new_exit_dt.time(),
            total_hours=total_duration.total_seconds() / 3600,
        )

    def transform(self, report: AttendanceReport) -> AttendanceReport:
        transformed_rows = [self.transform_row(row) for row in report.rows]
        return replace(report, rows=transformed_rows)