# Architecture Decision Log (ADR)

## ADR 1: Use of Frozen Dataclasses for Domain Models
- **Status:** Approved
- **Context:** Ensuring the integrity of attendance data from the moment of capture and preventing unintended modifications.
- **Decision:** Use `@dataclass(frozen=True)` for all core models (`AttendanceRow`, `AttendanceReport`).

## ADR 2: OCR Pipeline with Hebrew Support and Artifact Cleaning
- **Status:** Approved
- **Context:** Attendance reports contain mixed text (Hebrew, English, numbers), and there is a tendency for OCR to misidentify the `|` character instead of the digit `1`.
- **Decision:** Combine `pdf2image` and `pytesseract` with multi-language support (`heb+eng`) and a built-in cleaning mechanism.

## ADR 3: Template Method Pattern for Report Parsing
- **Status:** Approved
- **Context:** Different report types share a common workflow but differ in data row extraction and metadata parsing.
- **Decision:** Implement an abstract base class (`BaseParser`) that applies the Template Method design pattern.

## ADR 4: Factory Method Pattern for Parser Management
- **Status:** Approved
- **Context:** Avoid complex and rigid `if/elif` conditional statements in the main flow when selecting the appropriate parser.
- **Decision:** Use a registry-based `ParserFactory` class to instantiate parsers in a clean, modular way.

## ADR 5: Concrete Parser Implementation for Type A Reports
- **Status:** Approved
- **Context:** Type A reports have a dedicated column structure and layout requiring specialized row extraction, header filtering, and safe type conversion.
- **Decision:** Implement `TypeAParser` extending `BaseParser` with registration in `ParserFactory`.

## ADR 6: Concrete Parser Implementation for Type B Reports
- **Status:** Approved
- **Context:** Type B reports contain additional fields and a slightly different structure (e.g., tracking breaks and overtime) but map to the same unified domain model.
- **Decision:** Implement `TypeBParser` extending `BaseParser`, utilizing the Template Method pattern to isolate structural differences.

## ADR 7: Strategy Pattern for the Transformation Layer
- **Status:** Approved
- **Context:** Transformation and business rules vary depending on the report type (Type A vs Type B), requiring decoupling from the main execution logic.
- **Decision:** Implement an abstract strategy base class (`BaseTransformationStrategy`), concrete strategies for each report type, and a central `TransformationService` based on a registry that returns new immutable domain instances.
## ADR 8: Abstract Renderer Design for Output Generation
- **Status:** Accepted
- **Context:** Processed and transformed attendance reports must be exportable into readable formats (such as HTML) while guaranteeing original source files remain pristine and rendering logic is fully decoupled from parsing and transformation tiers.
- **Decision:** Implement an abstract base renderer (`BaseRenderer`), a concrete HTML renderer (`HtmlRenderer`) supporting RTL Hebrew layout, and a coordinating `RendererService` adhering to the Dependency Inversion Principle.

