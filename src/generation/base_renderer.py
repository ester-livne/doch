from abc import ABC, abstractmethod
from src.domain.models import AttendanceReport

class BaseRenderer(ABC):
    """Abstract base class for report rendering strategies."""

    @abstractmethod
    def render(self, report: AttendanceReport, output_path: str) -> str:
        """Renders the attendance report to a specified output path and returns the file path."""
        pass