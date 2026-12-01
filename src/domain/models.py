from dataclasses import dataclass
from datetime import date, time
from typing import Optional, List

@dataclass(frozen=True)
class AttendanceRow:
    employee_id: str
    employee_name: str
    date: date
    breake_time_in: Optional[time]
    breake_time_out: Optional[time]
    check_in: Optional[time]
    check_out: Optional[time]
    total_hours: Optional[float]
    status: str

@dataclass(frozen=True)
class AttendanceReport:
    report_id: str
    report_type: str
    start_date: date
    end_date: date
    rows: List[AttendanceRow]

    @property
    def summary(self) -> float:
        return sum(row.total_hours or 0.0 for row in self.rows)