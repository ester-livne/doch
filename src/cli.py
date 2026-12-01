import argparse
import os
import re
import sys
from pathlib import Path

from src.generation.renderer_service import RendererService
from src.parsing.classifier import ReportClassifier
from src.parsing.ocr import OCRService
from src.parsing.parser_factory import ParserFactory
from src.transformation.transformation_service import TransformationService


def extract_report_id(text_pages: list[str], pdf_path: Path) -> str:
    match = re.search(r"Report\s*ID\s*:\s*([A-Za-z0-9_-]+)", "\n".join(text_pages), re.IGNORECASE)
    return match.group(1) if match else pdf_path.stem


def resolve_output_path(output_argument: str, report_id: str) -> str:
    output_path = Path(output_argument)
    if output_path.suffix.lower() == ".html" or output_path.suffix.lower() == ".htm":
        return str(output_path)
    return str(output_path / f"{report_id}.html")


def process_report(pdf_path: Path, output_argument: str) -> str:
    if not pdf_path.is_file():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    text_pages = OCRService().extract_text_from_pdf(str(pdf_path))
    if not text_pages:
        raise ValueError("OCR did not extract any text from the PDF")

    report_type = ReportClassifier().classify(text_pages)
    report_id = extract_report_id(text_pages, pdf_path)
    raw_report = ParserFactory().create_parser(report_type).parse(report_id, text_pages)
    del text_pages
    transformed_report = TransformationService().transform(raw_report)

    output_path = resolve_output_path(output_argument, report_id)
    return RendererService().generate(transformed_report, output_path)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Process an attendance PDF and generate an HTML report")
    parser.add_argument("pdf_path", type=Path, help="Path to the attendance PDF")
    parser.add_argument("-o", "--output", required=True, help="Output directory or HTML file")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    try:
        output_path = process_report(args.pdf_path, args.output)
        print(f"Generated report: {output_path}")
    except (FileNotFoundError, ValueError, RuntimeError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
