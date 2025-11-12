# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

The JSON-Based Omnis Project Format feature enables Omnis Studio 7 developers to export Omnis libraries to a structured JSON format and import them back with 100% functional equivalence. The format uses a root `.omnisproj` file with separate JSON files for each component type (windows, menus, tables, reports, searches), procedure code stored in UTF-8 text files, and binary resources in native formats. This enables version control workflows, collaborative development, external editing, and modern development practices for Omnis applications.

**Technical Approach**: Implement an Omnis Studio 7 library with menu commands for import/export. Use custom JSON Schema validator (implemented in Omnis) for validation. Leverage Omnis `$formats` API for library manipulation. Store all project artifacts as JSON (following JSON Schema Draft-07 with schema inheritance) and text files for maximum compatibility with version control systems and diff tools. Support round-trip export-import with validation at each stage.

## Technical Context

**Language/Version**: Omnis Studio 7 (Omnis programming language for import/export implementation)  
**Primary Dependencies**: JSON Schema validation library (NEEDS CLARIFICATION which Omnis-compatible solution), UTF-8 file handling, Omnis Studio 7 API for library manipulation  
**Storage**: File system (JSON files, procedure text files, binary resources in organized directory structure)  
**Testing**: NEEDS CLARIFICATION - Omnis testing approach (manual testing, automated test procedures, round-trip validation scripts)  
**Target Platform**: Windows/macOS (wherever Omnis Studio 7 runs)  
**Project Type**: Single project (Omnis library with import/export tools)  
**Performance Goals**: Export medium library (100 windows, 50 menus, 20 files, 200 procedures) in <30 seconds; Validation of 500 components in <5 seconds  
**Constraints**: Must preserve 100% functional equivalence through round-trip; Must produce human-readable, diff-friendly JSON; Must handle UTF-8 with BOM for procedure files  
**Scale/Scope**: Support libraries with 1000+ components; Handle complex UI layouts with nested objects; Support all Omnis 7 component types (windows, menus, tables/files, reports, searches)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Schema-First**: All new formats have JSON schemas defined - FR-002 requires separate JSON schemas for each Omnis 7 component type; FR-003 supports schema inheritance
- [x] **Round-Trip Fidelity**: Import/export preserves all functionality - FR-008 explicitly requires preservation of all functional behavior; SC-001 requires 100% functional equivalence
- [x] **Source Control Friendly**: Changes produce readable diffs - FR-001a organizes components by type for clean diffs; FR-005b requires human-readable layouts; SC-008 validates readability in diff tools
- [x] **Omnis Language Preservation**: Language semantics maintained - FR-005 stores pure Omnis programming language code; FR-015 handles encoding properly
- [x] **Modular Architecture**: Components properly separated - FR-005 separates procedures into individual files; FR-005a separates binary resources; FR-002 defines schemas independently

**Initial Status**: ✅ PASS - All core principles are explicitly addressed in functional requirements

**Post-Design Status**: ✅ PASS - Design phase artifacts confirm compliance:
- **Schema-First**: 9 JSON Schema files created in `contracts/` directory (base schemas + component schemas)
- **Round-Trip Fidelity**: Data model defines complete export/import flow with validation; test structure includes round-trip tests
- **Source Control Friendly**: JSON files use consistent formatting; procedures in separate .omh files; deterministic structure
- **Omnis Language Preservation**: Procedures stored as UTF-8 with BOM text files; no translation or transformation
- **Modular Architecture**: Import/export separated; component-specific handlers; schemas independent of implementation

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
src/
├── import/
│   ├── JsonProjectImporter.omnis      # Main import orchestrator
│   ├── SchemaValidator.omnis          # Custom JSON Schema validator
│   ├── ComponentImporter.omnis        # Base component import logic
│   ├── WindowImporter.omnis           # Window-specific import
│   ├── MenuImporter.omnis             # Menu-specific import
│   ├── TableImporter.omnis            # Table/file-specific import
│   ├── ReportImporter.omnis           # Report-specific import
│   └── SearchImporter.omnis           # Search-specific import
├── export/
│   ├── JsonProjectExporter.omnis      # Main export orchestrator
│   ├── ComponentExporter.omnis        # Base component export logic
│   ├── WindowExporter.omnis           # Window-specific export
│   ├── MenuExporter.omnis             # Menu-specific export
│   ├── TableExporter.omnis            # Table/file-specific export
│   ├── ReportExporter.omnis           # Report-specific export
│   └── SearchExporter.omnis           # Search-specific export
├── models/
│   ├── ProjectModel.omnis             # OmnisProject data structure
│   ├── ComponentModel.omnis           # Base component model
│   └── ValidationResult.omnis         # Validation result structures
├── utils/
│   ├── FileUtils.omnis                # File I/O utilities (UTF-8 with BOM)
│   ├── PathUtils.omnis                # Path normalization utilities
│   ├── JsonUtils.omnis                # JSON parsing/serialization helpers
│   └── OmnisApiUtils.omnis            # $formats API wrappers
└── menus/
    └── OIDLLOMenu.omnis               # Menu commands for import/export

tests/
├── test-libraries/
│   ├── SimpleTest.lbs                 # Small library for basic tests
│   ├── ComplexTest.lbs                # Large library with all component types
│   └── expected-json/                 # Expected JSON output for comparison
├── RoundTripTest.omnis                # Round-trip validation procedures
├── SchemaValidationTest.omnis         # Schema validation tests
└── ComponentTest.omnis                # Individual component import/export tests

schemas/
├── base/
│   ├── component.schema.json
│   ├── metadata.schema.json
│   ├── procedure-ref.schema.json
│   └── field-layout.schema.json
├── omnisproj.schema.json
├── window.schema.json
├── menu.schema.json
├── table.schema.json
├── report.schema.json
└── search.schema.json

templates/
├── minimal-project/
│   ├── .omnisproj
│   └── windows/
│       ├── MainWindow.json
│       └── procedures/
│           └── MainWindow_construct.omh
└── full-project/
    ├── .omnisproj
    ├── windows/
    ├── menus/
    ├── tables/
    ├── reports/
    └── searches/
```

**Structure Decision**: Single Omnis library project with modular import/export components. Import and export functionality are separated into distinct modules with component-type-specific handlers. Schemas are maintained separately for validation and documentation. Test libraries and templates support development and user adoption.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
