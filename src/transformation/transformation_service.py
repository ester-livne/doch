from typing import Dict, Type
from src.constants import ReportType
from src.domain.models import AttendanceReport
from src.transformation.base_transformation import BaseTransformationStrategy
from src.transformation.type_a_transformation import TypeATransformationStrategy
from src.transformation.type_b_transformation import TypeBTransformationStrategy

class TransformationService:
    """שירות המנהל את בחירת אסטרטגיית הטרנספורמציה ללא משפטי תנאי בלוגיקה העסקית."""

    def __init__(self) -> None:
        self._registry: Dict[ReportType, Type[BaseTransformationStrategy]] = {}
        self._registry[ReportType.TYPE_A] = TypeATransformationStrategy
        self._registry[ReportType.TYPE_B] = TypeBTransformationStrategy

    def register_strategy(self, report_type: ReportType, strategy_class: Type[BaseTransformationStrategy]) -> None:
        self._registry[report_type] = strategy_class

    def transform(self, report: AttendanceReport) -> AttendanceReport:
        strategy_class = self._registry.get(report.report_type)
        if not strategy_class:
            raise ValueError(f"לא נמצאה אסטרטגיית טרנספורמציה עבור סוג הדו\"ח: {report.report_type}")
        strategy = strategy_class()
        return strategy.transform(report)