from src.domain.models import AttendanceReport
from src.generation.base_renderer import BaseRenderer
from src.generation.html_renderer import HtmlRenderer

class RendererService:
    """Service coordinating output report generation without touching source files."""

    def __init__(self, renderer: BaseRenderer = None) -> None:
        self._renderer = renderer or HtmlRenderer()

    def set_renderer(self, renderer: BaseRenderer) -> None:
        self._renderer = renderer

    def generate(self, report: AttendanceReport, output_path: str) -> str:
        return self._renderer.render(report, output_path)