from abc import ABC, abstractmethod
from src.domain.models import AttendanceReport

class BaseTransformationStrategy(ABC):
    """מחלקת בסיס אבסטרקטית לאסטרטגיות טרנספורמציה של דוחות נוכחות."""

    @abstractmethod
    def transform(self, report: AttendanceReport) -> AttendanceReport:
        """מבצע טרנספורמציה על דוח הנוכחות ומחזיר מופע חדש ומועשר."""
        pass