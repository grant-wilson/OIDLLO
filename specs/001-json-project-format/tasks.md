# Tasks: JSON-Based Omnis Project Format

**Feature Branch**: `001-json-project-format`  
**Input**: Design documents from `/specs/001-json-project-format/`
**Prerequisites**: plan.md ✓, spec.md ✓, research.md ✓, data-model.md ✓, contracts/ ✓

**Tests**: Not explicitly requested in feature specification - focusing on implementation and round-trip validation

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Source**: `src/` at repository root
- **Tests**: `tests/` at repository root
- **Schemas**: `specs/001-json-project-format/contracts/`
- **Templates**: `templates/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure for Omnis library development

- [ ] T001 Create project structure with src/, tests/, schemas/, templates/ directories
- [ ] T002 Copy JSON schemas from specs/001-json-project-format/contracts/ to project schemas/ directory
- [ ] T003 [P] Create test libraries directory structure in tests/test-libraries/ with SimpleTest and ComplexTest placeholders
- [ ] T004 [P] Create templates directory structure with templates/minimal-project/ and templates/full-project/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T005 Implement JsonUtils.omnis in src/utils/ for JSON parsing/serialization using Omnis $fromJSON() and $toJSON()
- [ ] T006 [P] Implement FileUtils.omnis in src/utils/ for UTF-8 with BOM file I/O operations
- [ ] T007 [P] Implement PathUtils.omnis in src/utils/ for path normalization (forward slashes, relative paths)
- [ ] T008 [P] Implement OmnisApiUtils.omnis in src/utils/ for $formats API wrappers and component manipulation
- [ ] T009 Create base ProjectModel.omnis in src/models/ representing OmnisProject root entity
- [ ] T010 [P] Create base ComponentModel.omnis in src/models/ representing abstract Component entity
- [ ] T011 [P] Create ValidationResult.omnis in src/models/ for storing validation errors and warnings
- [ ] T012 Implement SchemaValidator.omnis in src/import/ with basic required field and type validation
- [ ] T013 Create OIDLLOMenu.omnis in src/menus/ with menu structure for "Export to JSON Project" and "Import JSON Project" commands
- [ ] T014 Create RoundTripTest.omnis in tests/ for round-trip validation infrastructure
- [ ] T015 Create test library SimpleTest.lbs in tests/test-libraries/ with basic window and menu for testing
- [ ] T016 Create expected JSON output in tests/test-libraries/expected-json/ for SimpleTest.lbs

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Import JSON Project to Create Omnis Library (Priority: P1) 🎯 MVP

**Goal**: Enable developers to create a working Omnis library from a JSON project directory (from export or manually created from templates), supporting both collaboration workflows and manual project bootstrapping.

**Independent Test**: Take a JSON project (previously exported OR manually created from templates), run import, verify resulting Omnis library is functional with all components working correctly.

### Implementation for User Story 1

- [ ] T017 [P] [US1] Create ComponentImporter.omnis in src/import/ with base component import logic (read JSON, validate, create component)
- [ ] T018 [P] [US1] Create WindowImporter.omnis in src/import/ with window-specific import (fields, buttons, layout, procedures)
- [ ] T019 [P] [US1] Create MenuImporter.omnis in src/import/ with menu-specific import (menu items from procedure labels, procedures 0-20)
- [ ] T020 [P] [US1] Create TableImporter.omnis in src/import/ with table/file-specific import (field definitions, indexes, constraints)
- [ ] T021 [P] [US1] Create ReportImporter.omnis in src/import/ with report-specific import (sections, page setup, report fields)
- [ ] T022 [P] [US1] Create SearchImporter.omnis in src/import/ with search-specific import (search fields, target file reference)
- [ ] T023 [US1] Implement JsonProjectImporter.omnis in src/import/ as main import orchestrator (read .omnisproj, delegate to component importers, resolve references)
- [ ] T024 [US1] Add procedure code import functionality to ComponentImporter.omnis (read .omh files with UTF-8 BOM, attach to component methods)
- [ ] T025 [US1] Add binary resource import functionality to ComponentImporter.omnis (read resource files from resources/ directory, attach to components)
- [ ] T026 [US1] Implement validation for .omnisproj file in JsonProjectImporter.omnis against omnisproj.schema.json
- [ ] T027 [US1] Implement validation for component JSON files in each component importer against respective schemas
- [ ] T028 [US1] Add error handling and reporting to JsonProjectImporter.omnis (detailed error messages with file paths and line numbers)
- [ ] T029 [US1] Connect JsonProjectImporter.omnis to "Import JSON Project" menu command in OIDLLOMenu.omnis
- [ ] T030 [US1] Create minimal template files in templates/minimal-project/ (.omnisproj, basic MainWindow.json, MainWindow_construct.omh)
- [ ] T031 [US1] Test import with SimpleTest expected JSON from tests/test-libraries/expected-json/
- [ ] T032 [US1] Test import with manually created project from templates/minimal-project/
- [ ] T033 [US1] Validate round-trip: export SimpleTest.lbs → import → verify functional equivalence using RoundTripTest.omnis

**Checkpoint**: At this point, User Story 1 should be fully functional - developers can import JSON projects to create working Omnis libraries

---

## Phase 4: User Story 2 - Export Existing Omnis Library to JSON (Priority: P2)

**Goal**: Enable developers to convert existing Omnis libraries to JSON format for version control and collaborative development.

**Independent Test**: Open an existing Omnis library, execute export, verify all library components are correctly represented in generated JSON structure with valid schemas.

### Implementation for User Story 2

- [ ] T034 [P] [US2] Create ComponentExporter.omnis in src/export/ with base component export logic (read component, extract attributes, write JSON)
- [ ] T035 [P] [US2] Create WindowExporter.omnis in src/export/ with window-specific export (fields, buttons, layout, nested objects)
- [ ] T036 [P] [US2] Create MenuExporter.omnis in src/export/ with menu-specific export (menu structure, procedure labels as menu items)
- [ ] T037 [P] [US2] Create TableExporter.omnis in src/export/ with table/file-specific export (field definitions, data types, indexes)
- [ ] T038 [P] [US2] Create ReportExporter.omnis in src/export/ with report-specific export (sections, page layout, report fields)
- [ ] T039 [P] [US2] Create SearchExporter.omnis in src/export/ with search-specific export (search criteria, target file)
- [ ] T040 [US2] Implement JsonProjectExporter.omnis in src/export/ as main export orchestrator (enumerate $formats, delegate to component exporters, generate .omnisproj)
- [ ] T041 [US2] Add procedure code export functionality to ComponentExporter.omnis (extract method code, write to .omh files with UTF-8 BOM)
- [ ] T042 [US2] Add binary resource export functionality to ComponentExporter.omnis (extract resources, write to resources/ directory)
- [ ] T043 [US2] Implement directory structure creation in JsonProjectExporter.omnis (windows/, menus/, tables/, reports/, searches/, resources/)
- [ ] T044 [US2] Add metadata extraction and generation in JsonProjectExporter.omnis (creation date, modification date, author)
- [ ] T045 [US2] Implement ComponentReferences generation in JsonProjectExporter.omnis (organize by type, generate relative paths)
- [ ] T046 [US2] Add attribute filtering to ComponentExporter.omnis (exclude read-only attributes except creation/modification dates)
- [ ] T047 [US2] Connect JsonProjectExporter.omnis to "Export to JSON Project" menu command in OIDLLOMenu.omnis
- [ ] T048 [US2] Create ComplexTest.lbs in tests/test-libraries/ with diverse components (multiple windows, menus, tables, reports, searches)
- [ ] T049 [US2] Test export with SimpleTest.lbs and verify output matches expected JSON structure
- [ ] T050 [US2] Test export with ComplexTest.lbs and verify all component types are correctly exported
- [ ] T051 [US2] Validate round-trip: export ComplexTest.lbs → import → export again → compare JSON (should be identical)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work - complete export/import cycle with round-trip fidelity

---

## Phase 5: User Story 3 - Validate JSON Schema Compliance (Priority: P3)

**Goal**: Enable developers to verify that manually edited or tool-generated JSON files comply with schemas before importing.

**Independent Test**: Create various JSON files (valid, invalid, missing fields, incorrect types) and verify validator correctly identifies all schema violations.

### Implementation for User Story 3

- [ ] T052 [P] [US3] Enhance SchemaValidator.omnis with enum validation for Omnis data types (kCharacter, kNumber, kDate, etc.)
- [ ] T053 [P] [US3] Add string pattern validation to SchemaValidator.omnis for Omnis identifiers (alphanumeric, starts with letter, max 32 chars)
- [ ] T054 [P] [US3] Add file path validation to SchemaValidator.omnis (relative paths, forward slashes, correct extensions)
- [ ] T055 [US3] Add nested object validation to SchemaValidator.omnis (fields arrays, button arrays, procedure references)
- [ ] T056 [US3] Implement schema reference resolution in SchemaValidator.omnis (handle $ref to base schemas)
- [ ] T057 [US3] Add unknown field handling to SchemaValidator.omnis (warnings for unknown fields, not errors)
- [ ] T058 [US3] Create standalone validation menu command in OIDLLOMenu.omnis ("Validate JSON Project")
- [ ] T059 [US3] Implement validation reporting in SchemaValidator.omnis (group errors by file, show field paths)
- [ ] T060 [US3] Create SchemaValidationTest.omnis in tests/ with test cases for each validation rule
- [ ] T061 [US3] Create invalid test JSON files in tests/test-libraries/invalid/ (missing required fields, wrong types, invalid identifiers)
- [ ] T062 [US3] Test validation with valid JSON projects (SimpleTest, ComplexTest expected JSON) - should pass
- [ ] T063 [US3] Test validation with invalid JSON files - should report specific errors
- [ ] T064 [US3] Test validation performance with large project (500+ components) - should complete in <5 seconds

**Checkpoint**: All validation rules implemented and tested - developers can validate projects before import

---

## Phase 6: User Story 4 - Modify Project Structure Externally (Priority: P4)

**Goal**: Enable developers to use external tools (text editors, search tools, automation) to manage and modify projects.

**Independent Test**: Export a project, make file system changes (rename procedures, move files, edit code), import and verify changes are correctly incorporated.

### Implementation for User Story 4

- [ ] T065 [P] [US4] Add path resolution robustness to PathUtils.omnis (handle missing files, case sensitivity, path normalization)
- [ ] T066 [P] [US4] Add file existence checking to JsonProjectImporter.omnis with clear error messages for missing files
- [ ] T067 [US4] Add reference validation to JsonProjectImporter.omnis (verify all procedure file paths exist before import)
- [ ] T068 [US4] Implement procedure file change detection in ComponentImporter.omnis (compare timestamps, detect external edits)
- [ ] T069 [US4] Add support for component file reorganization in JsonProjectImporter.omnis (read paths from .omnisproj regardless of directory structure)
- [ ] T070 [US4] Create ComponentTest.omnis in tests/ for testing individual component import/export scenarios
- [ ] T071 [US4] Test renaming procedure files and updating references in component JSON - import should work
- [ ] T072 [US4] Test editing procedure code in text editor - import should incorporate changes
- [ ] T073 [US4] Test reorganizing component files into subdirectories - import should work with updated .omnisproj paths
- [ ] T074 [US4] Test moving resources to different directories - import should work with updated resource references
- [ ] T075 [US4] Validate round-trip with external modifications: export → edit externally → import → verify changes present

**Checkpoint**: All user stories implemented and tested - complete JSON project format functionality

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Documentation, optimization, and final validation

- [ ] T076 [P] Add comprehensive code comments to all Omnis source files
- [ ] T077 [P] Create user documentation in docs/ for using import/export menu commands
- [ ] T078 [P] Create developer documentation in docs/ for extending component importers/exporters
- [ ] T079 Test performance with large library (100 windows, 50 menus, 20 files, 200 procedures) - export should complete in <30 seconds
- [ ] T080 Verify all success criteria from spec.md are met (SC-001 through SC-008)
- [ ] T081 Run complete quickstart.md validation walkthrough
- [ ] T082 Create full-project template in templates/full-project/ with examples of all component types
- [ ] T083 [P] Create example JSON files in specs/001-json-project-format/examples/ for documentation
- [ ] T084 Final round-trip validation with multiple diverse libraries
- [ ] T085 Package OIDLLO library for distribution with all menus and utilities

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User Story 1 (Import) SHOULD complete before User Story 2 (Export) for testing convenience
  - User Story 2 (Export) enables better testing of User Story 1 (can export → import)
  - User Story 3 (Validate) can proceed in parallel with User Stories 1-2
  - User Story 4 (External Modifications) depends on User Stories 1-2 being complete
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1) - Import**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2) - Export**: Can start after Foundational (Phase 2) - Benefits from US1 for testing but not strictly dependent
- **User Story 3 (P3) - Validate**: Can start after Foundational (Phase 2) - Independent but enhances US1
- **User Story 4 (P4) - External Modifications**: Depends on US1 (Import) and US2 (Export) being complete

### Within Each User Story

**User Story 1 (Import)**:
- Component importers (T017-T022) can be developed in parallel [P]
- Main orchestrator (T023) depends on component importers
- Validation (T026-T028) can be developed in parallel with importers
- Testing (T031-T033) depends on all import functionality

**User Story 2 (Export)**:
- Component exporters (T034-T039) can be developed in parallel [P]
- Main orchestrator (T040) depends on component exporters
- Resource/procedure export (T041-T042) can be developed in parallel with exporters
- Testing (T049-T051) depends on all export functionality

**User Story 3 (Validate)**:
- Validation enhancements (T052-T054) can be developed in parallel [P]
- Schema reference resolution (T055-T056) builds on enhancements
- Testing (T060-T064) depends on all validation features

**User Story 4 (External Modifications)**:
- Path resolution and file checking (T065-T067) can be developed in parallel [P]
- Testing (T071-T075) depends on all robustness features

### Parallel Opportunities

**Setup Phase**: T003 and T004 can run in parallel

**Foundational Phase**:
- T006, T007, T008 (utility classes) can run in parallel [P]
- T010, T011 (model classes) can run in parallel [P]

**User Story 1**:
- T017, T018, T019, T020, T021, T022 (all component importers) can run in parallel
- T026, T027 (validation for different file types) can run in parallel

**User Story 2**:
- T034, T035, T036, T037, T038, T039 (all component exporters) can run in parallel
- T041, T042 (resource/procedure export) can run in parallel

**User Story 3**:
- T052, T053, T054 (validation enhancements) can run in parallel

**User Story 4**:
- T065, T066, T067 (robustness enhancements) can run in parallel

**Polish Phase**:
- T076, T077, T078, T083 (documentation tasks) can run in parallel

---

## Parallel Example: User Story 1 (Import)

```bash
# Launch all component importers together:
Task T017: "Create ComponentImporter.omnis in src/import/"
Task T018: "Create WindowImporter.omnis in src/import/"
Task T019: "Create MenuImporter.omnis in src/import/"
Task T020: "Create TableImporter.omnis in src/import/"
Task T021: "Create ReportImporter.omnis in src/import/"
Task T022: "Create SearchImporter.omnis in src/import/"

# Once importers complete, proceed with orchestrator:
Task T023: "Implement JsonProjectImporter.omnis in src/import/"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Import)
4. **STOP and VALIDATE**: Test import with templates and existing JSON projects
5. Deploy/demo import functionality

**Value**: Developers can immediately start importing JSON projects (from templates or received from others) to create Omnis libraries.

### Incremental Delivery

1. **Setup + Foundational** → Foundation ready
2. **+ User Story 1 (Import)** → Test independently → Can import JSON projects (MVP!)
3. **+ User Story 2 (Export)** → Test independently → Full round-trip capability
4. **+ User Story 3 (Validate)** → Test independently → Can validate before import
5. **+ User Story 4 (External Modifications)** → Test independently → Full external editing workflow
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. **Team completes Setup + Foundational together** (T001-T016)
2. **Once Foundational is done:**
   - Developer A: User Story 1 (Import) - T017-T033
   - Developer B: User Story 2 (Export) - T034-T051
   - Developer C: User Story 3 (Validate) - T052-T064
3. **After US1 and US2 complete:**
   - Developer D: User Story 4 (External Modifications) - T065-T075
4. **All developers**: Polish & validation - T076-T085

---

## Summary

**Total Tasks**: 85

**Task Count by User Story**:
- Setup (Phase 1): 4 tasks
- Foundational (Phase 2): 12 tasks (BLOCKING)
- User Story 1 - Import (P1): 17 tasks
- User Story 2 - Export (P2): 18 tasks
- User Story 3 - Validate (P3): 13 tasks
- User Story 4 - External Modifications (P4): 11 tasks
- Polish (Phase 7): 10 tasks

**Parallel Opportunities Identified**:
- Setup: 2 parallel tasks
- Foundational: 5 parallel tasks
- User Story 1: 6 parallel tasks (component importers)
- User Story 2: 8 parallel tasks (component exporters + resource handling)
- User Story 3: 3 parallel tasks (validation enhancements)
- User Story 4: 3 parallel tasks (robustness features)
- Polish: 4 parallel tasks (documentation)

**Independent Test Criteria**:
- **US1**: Import a JSON project (from export or templates) → verify functional Omnis library
- **US2**: Export existing library → verify valid JSON structure matching schemas
- **US3**: Validate valid/invalid JSON files → verify correct error detection
- **US4**: Export → modify externally → import → verify changes incorporated

**Suggested MVP Scope**: Phase 1 (Setup) + Phase 2 (Foundational) + Phase 3 (User Story 1 - Import)

**Format Validation**: ✓ All tasks follow checklist format with checkbox, ID, optional [P] marker, [Story] label (for user story phases), and file paths

---

## Notes

- All tasks follow strict checklist format: `- [ ] [ID] [P?] [Story?] Description with file path`
- [P] indicates tasks that can run in parallel (different files, no dependencies)
- [Story] labels (US1, US2, US3, US4) map tasks to user stories for traceability
- Omnis programming language files use .omnis extension for source files
- Procedure files use .omh extension (Omnis Method Header)
- Test libraries use .lbs extension (Omnis Library Binary Storage)
- Each user story can be independently completed and tested
- Round-trip validation is the critical test for success
- Constitution principles satisfied: Schema-First, Round-Trip Fidelity, Source Control Friendly, Omnis Language Preservation, Modular Architecture
