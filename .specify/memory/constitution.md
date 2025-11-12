<!-- Sync Impact Report
Version change: N/A → 1.0.0 (Initial constitution)
Added sections:
  - Core Principles (5 principles)
  - Compatibility Standards
  - Development Workflow
  - Governance
Templates requiring updates: 
  ✅ plan-template.md - added constitution check gates
  ✅ spec-template.md - added compatibility requirements section
  ✅ tasks-template.md - added schema validation task examples
Follow-up TODOs: 
  - Determine initial ratification date for constitution
-->

# OIDLLO Constitution

## Core Principles

### I. Schema-First Development
All Omnis format objects MUST be defined by JSON schemas before implementation. Schema validation MUST pass before any format is accepted. Schema changes require version increments and migration documentation. This ensures consistency and interoperability across all tools.

### II. Round-Trip Fidelity (NON-NEGOTIABLE)
Export followed by import MUST produce functionally identical Omnis libraries. No data loss, no behavior changes, no structural modifications. This principle is the foundation of trust for version control and collaboration.

### III. Source Control Friendly
All exported formats MUST be plain text JSON with deterministic ordering, meaningful file names following conventions, and support for incremental changes. Binary data MUST be base64 encoded with clear documentation. This enables effective diff, merge, and review workflows.

### IV. Omnis Language Preservation
The project MUST preserve Omnis programming language semantics exactly. Command text, variable scoping, data types, and control flow MUST match Omnis Studio behavior. Parser implementations MUST handle all documented Omnis constructs. This ensures code portability and developer familiarity.

### V. Modular Architecture
Components MUST be separable: schema definitions independent of implementation, import/export tools independent of runtime, parsers independent of generators. Each module MUST have clear interfaces and be independently testable.

## Compatibility Standards

### Omnis Version Support
- Primary target: Omnis Studio 10.x and later
- Legacy support: Best effort for Omnis 7+ through conversion utilities
- Forward compatibility: Schema versioning to support future Omnis releases

### Platform Requirements
- JSON Schema: Draft-07 or later
- Character encoding: UTF-8 throughout
- Line endings: Normalized to LF in repository, preserved in working copies
- Path separators: Forward slashes in JSON, platform-specific in tools

## Development Workflow

### Schema Changes
1. Propose change with rationale and impact analysis
2. Update schema with version increment
3. Update example files to validate schema
4. Document migration path for existing projects
5. Update import/export tools to handle new schema

### Testing Requirements
- Unit tests for each schema validation
- Round-trip tests for every format type (window, file, menu, report, search)
- Integration tests for complete project import/export
- Regression tests for known edge cases
- Performance tests for large libraries (>1000 objects)

### Code Review Checklist
- [ ] Schema validation passes
- [ ] Round-trip tests pass
- [ ] Documentation updated
- [ ] Examples provided
- [ ] Breaking changes documented
- [ ] Version numbers updated appropriately

## Governance

### Amendment Procedure
Constitution amendments require:
1. Written proposal with rationale
2. Impact assessment on existing principles
3. Review period of at least 3 days
4. Documentation of decision and migration plan

### Version Policy
- MAJOR: Breaking changes to schemas or core principles
- MINOR: New format support, additional features
- PATCH: Bug fixes, documentation, non-breaking improvements

### Compliance Verification
- All pull requests MUST reference relevant principles
- Schema changes MUST include validation tests
- Breaking changes MUST include migration documentation
- Complex features MUST justify complexity against Principle V (Modular Architecture)

### Development Guidance
Use the documentation index at `/docs/index.md` for understanding the Omnis programming environment. Refer to `/docs/dev/` for developer guides and `/docs/ref/` for command reference when implementing Omnis language features.

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE): Initial adoption date unknown | **Last Amended**: 2025-11-11
