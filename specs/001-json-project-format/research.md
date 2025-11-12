# Research: JSON-Based Omnis Project Format

**Feature Branch**: `001-json-project-format`  
**Research Date**: November 11, 2025  
**Phase**: 0 - Outline & Research

## Overview

This document consolidates research findings for all technical decisions and clarifications needed to implement the JSON-based Omnis project format feature.

## Research Tasks

### 1. JSON Schema Validation for Omnis

**Task**: Determine which JSON Schema validation approach is compatible with Omnis Studio 7

**Decision**: Implement custom JSON Schema validator in Omnis programming language

**Rationale**:
- Omnis Studio 7 does not have native JSON Schema validation libraries
- External dependencies would complicate deployment (violates self-contained library goal)
- Omnis has native JSON parsing capabilities via `$fromJSON()` and `$toJSON()`
- Custom validator can be optimized for the specific schemas needed
- Can be implemented incrementally starting with required field validation

**Alternatives Considered**:
1. **External Node.js/Python validator** - Rejected because it requires external runtime dependencies and complicates the "Omnis library with menu commands" delivery model
2. **Omnis external component wrapper** - Rejected due to platform-specific complexity and dependency management issues
3. **Pre-validation before import** - Rejected as partial solution; still need validation within Omnis for error reporting and recovery

**Implementation Notes**:
- Start with basic required field and type validation
- Use Omnis row/list variables to represent JSON structure
- Validate against schema definitions stored as Omnis constants or external JSON files
- Provide detailed error messages with field paths (e.g., "windows[2].fields[5].datatype")

---

### 2. Testing Approach for Omnis Applications

**Task**: Define testing strategy for Omnis Studio 7 import/export functionality

**Decision**: Hybrid approach with automated round-trip validation scripts and manual test procedures

**Rationale**:
- Omnis Studio 7 lacks modern unit testing frameworks
- Round-trip validation is the most critical test: export → import → compare
- Can automate comparison of library attributes programmatically
- Manual testing needed for UI validation and edge cases
- Test libraries can be version controlled for regression testing

**Alternatives Considered**:
1. **Fully manual testing** - Rejected as too error-prone and time-consuming for regression tests
2. **External test harness** - Rejected due to complexity of programmatically controlling Omnis Studio
3. **Third-party Omnis testing tools** - Rejected due to limited availability and additional dependencies

**Implementation Notes**:
- Create test library with diverse components (simple/complex windows, nested menus, various field types)
- Implement Omnis procedures that:
  - Export test library to JSON
  - Import JSON to new library
  - Compare original vs imported library programmatically
  - Report differences (should be zero for round-trip fidelity)
- Maintain manual test checklist for UI/visual validation
- Store test libraries and expected JSON output in version control

**Test Coverage Areas**:
- Round-trip fidelity for each component type
- Schema validation (valid/invalid JSON)
- Edge cases (empty components, maximum nesting, special characters)
- Performance testing (large libraries)
- Error handling (missing files, invalid references, corrupted JSON)

---

### 3. JSON Schema Validation Best Practices

**Task**: Research best practices for JSON Schema design with inheritance and validation

**Decision**: Use JSON Schema Draft-07 with `$ref` for inheritance and composition

**Rationale**:
- Draft-07 is widely supported and stable (newer drafts add complexity without critical benefits)
- `$ref` provides clean schema composition and inheritance
- `definitions` section allows shared schema fragments
- Supports strict validation with `additionalProperties: false` for known fields
- Allows forward compatibility with warnings by setting `additionalProperties: true` where needed

**Alternatives Considered**:
1. **JSON Schema Draft 2020-12** - Rejected as unnecessarily complex for this use case
2. **Custom schema format** - Rejected to maintain interoperability with standard tools
3. **No formal schemas** - Rejected as violates Constitution Principle I (Schema-First)

**Schema Architecture**:
```
schemas/
├── base/
│   ├── component.schema.json       # Base component with common attributes
│   ├── procedure-ref.schema.json   # Procedure reference structure
│   └── metadata.schema.json        # Creation/modification timestamps
├── omnisproj.schema.json           # Root project file
├── window.schema.json              # Inherits from component.schema.json
├── menu.schema.json                # Inherits from component.schema.json
├── file.schema.json                # Inherits from component.schema.json
├── report.schema.json              # Inherits from component.schema.json
└── search.schema.json              # Inherits from component.schema.json
```

**Best Practices Applied**:
- Use descriptive property names matching Omnis terminology
- Include `title` and `description` for all properties
- Use enums for constrained values (data types, component types)
- Validate string formats (paths, dates) where applicable
- Use `required` arrays to enforce mandatory fields
- Document breaking changes with schema version increments

---

### 4. UTF-8 File Handling in Omnis

**Task**: Research best practices for UTF-8 with BOM in Omnis Studio 7 and compatibility with text editors

**Decision**: Use UTF-8 with BOM for procedure text files; ensure Omnis file I/O properly encodes/decodes

**Rationale**:
- UTF-8 with BOM ensures Windows text editors (Notepad, VS Code) correctly detect encoding
- Omnis internal encoding may differ; explicit conversion needed during export/import
- BOM marker (`EF BB BF`) at file start signals UTF-8 to most tools
- Modern version control systems (Git) handle UTF-8 with BOM correctly

**Alternatives Considered**:
1. **UTF-8 without BOM** - Rejected due to potential encoding detection issues on Windows
2. **Platform-native encoding** (Windows-1252, Mac Roman) - Rejected as breaks cross-platform compatibility
3. **UTF-16** - Rejected as less compatible with version control and diff tools

**Implementation Notes**:
- Use Omnis `$open()` with explicit encoding parameter
- Test with non-ASCII characters (Unicode, special symbols) in procedure code
- Validate round-trip preserves character encoding exactly
- Document encoding requirements in project documentation

---

### 5. Project Structure and Organization

**Task**: Define optimal directory structure for JSON project format

**Decision**: Organize by component type with separate resources directory

**Rationale**:
- Groups related files together for easy navigation
- Matches Omnis Studio internal organization ($formats by type)
- Enables partial imports (e.g., import only windows)
- Clear separation of code (JSON/procedures) and binary resources
- Supports relative paths for portability

**Structure**:
```
project-root/
├── .omnisproj                    # Root project file
├── windows/
│   ├── MainWindow.json
│   ├── SettingsWindow.json
│   └── procedures/
│       ├── MainWindow_construct.omh
│       ├── MainWindow_evClick.omh
│       └── ...
├── menus/
│   ├── FileMenu.json
│   ├── EditMenu.json
│   └── procedures/
│       └── ...
├── tables/
│   ├── Customers.json
│   ├── Orders.json
│   └── procedures/
│       └── ...
├── reports/
│   ├── InvoiceReport.json
│   └── procedures/
│       └── ...
├── searches/
│   ├── CustomerSearch.json
│   └── procedures/
│       └── ...
├── resources/
│   ├── images/
│   │   ├── logo.png
│   │   └── icon.ico
│   └── data/
│       └── sample-data.json
└── schemas/
    ├── omnisproj.schema.json
    └── ...
```

**Alternatives Considered**:
1. **Flat structure** - Rejected as unmanageable for large projects
2. **Procedures embedded in component JSON** - Rejected as makes code diffs difficult
3. **One procedure directory at root** - Rejected as loses component association

---

### 6. Omnis Studio API for Library Manipulation

**Task**: Research Omnis Studio 7 API capabilities for programmatic library import/export

**Decision**: Use Omnis notation system and object manipulation commands

**Rationale**:
- Omnis provides `$formats` notation to enumerate and access all library components
- Each format type (windows, menus, files) has programmatic access to attributes
- Can create new components with `Do $formats.[type].$add()`
- Can set attributes via `$assign` and object notation
- Procedure code can be set via `$text` property

**Key Omnis APIs Used**:
- `$formats` - Access to all library components
- `$formats.$windows`, `$formats.$menus`, etc. - Component type lists
- `$obj(component_name)` - Get specific component reference
- `$attrs` - Enumerate component attributes
- `Do $assign(attribute, value)` - Set attribute values
- `$code` or `$text` - Access method/procedure code
- `$fromJSON()` / `$toJSON()` - JSON parsing

**Implementation Notes**:
- Export iterates through `$formats` and writes each component to JSON
- Import reads JSON and uses `$add()` to create components
- Attribute mapping required between Omnis internal names and JSON property names
- Some attributes may be read-only (skip during import)

---

## Summary of Technical Decisions

| Area | Decision | Impact |
|------|----------|--------|
| JSON Schema Validation | Custom Omnis implementation | Self-contained, no external dependencies |
| Testing Strategy | Automated round-trip + manual validation | Balanced automation and comprehensive coverage |
| Schema Format | JSON Schema Draft-07 with $ref | Standard, tool-compatible, supports inheritance |
| File Encoding | UTF-8 with BOM | Cross-platform, editor-compatible |
| Project Structure | Component-type directories | Organized, navigable, supports partial imports |
| Omnis API Approach | $formats notation system | Native Omnis capabilities, no extensions needed |

## Risk Mitigation

| Risk | Mitigation Strategy |
|------|---------------------|
| Custom validator bugs | Comprehensive test suite; start with strict validation |
| Encoding conversion errors | Explicit testing with non-ASCII characters; document encoding requirements |
| Incomplete API coverage | Incremental implementation; document unsupported attributes |
| Performance issues (large libraries) | Profile export/import; optimize critical paths; consider streaming for large files |
| Schema evolution complexity | Version all schemas; maintain backward compatibility; provide migration tools |

## Next Steps

With research complete, proceed to:
1. **Phase 1**: Design data model (entities, relationships, validation rules)
2. **Phase 1**: Generate JSON schemas and contract definitions
3. **Phase 1**: Create quickstart guide for developers
4. **Phase 1**: Update agent context with technology stack
