# Feature Specification: JSON-Based Omnis Project Format

**Feature Branch**: `001-json-project-format`  
**Created**: November 11, 2025  
**Status**: Draft  
**Input**: User description: "Develop a json based project format for developing omnis applications. This should have a root .omnisproj file and other specific schemas for windows, menus, files, etc. Each should be defined by a json schema with common schemas and schema inheritence used to reflect the structure of the format attributes. The root project file should contain all writable attributes of the library and pointers to the formats used. Formats like windows or menus should contain their attributes and an ordered array or paths to procedure files. Each procedure file will just be omnis programming language code. The end goal of this schema specification is to implement an omnis program that will import/export these projects."

## Clarifications

### Session 2025-11-11

- Q: For bootstrapping new projects, what approach should be used to help developers create JSON projects manually? → A: Provide minimal template files (.omnisproj, basic window/menu templates) that developers can copy and customize
- Q: Should the format target Omnis 7 exclusively or support multiple Omnis versions? → A: Target Omnis 7 exclusively - format represents only Omnis 7 components and attributes
- Q: Should the format support all Omnis 7 component types from the start, or focus on a prioritized subset? → A: All Omnis 7 component types (windows, menus, tables/files, reports, searches)
- Q: How should developers access and execute the export/import functionality? → A: Omnis 7 library with menu commands that developers install and run from within Omnis
- Q: How should procedures be organized in the JSON format for Omnis 7 components? → A: Single ordered array with metadata
- Q: How should the import handle existing data records in tables/files when converting from JSON? → A: Support optional data export/import - JSON can include data files but import works without them
- Q: When an import fails partway through, what should happen to maintain system reliability? → A: Leave partially imported components and report errors for developer to manually fix
- Q: When importing a JSON project that references external Omnis libraries, how should these be handled? → A: Import fails if any external library reference is detected (no external library support)
- Q: How should binary data or resources embedded in Omnis components be represented in the JSON format? → A: Store binary resources as separate files (PNG, ICO, etc.) with references in JSON
- Q: What level of schema validation should be performed during import? → A: Strict validation on required fields, warnings on unknown fields (allow forward compatibility)
- Q: For component attributes that reference other objects (like `$objs`, `$bobjs`, `$fvars` groups), how should the JSON schema represent these nested object collections? → A: Each group has dedicated schema object type with array of typed children (e.g., `fields: Field[]`, `buttons: Button[]`)
- Q: Should any read-only attributes (like `$ident`, `$moddate`, `$createdate`, `$disksize`) be stored in the JSON format? → A: Store only date/time metadata (creation, modification) for human reference, exclude runtime IDs
- Q: When exporting to JSON, how should complex UI layouts (window field positions, sizes, z-order) be represented? → A: Structured JSON with explicit coordinate/layout properties for each UI element (x, y, width, height, z-order)
- Q: For table structure JSON schemas (mirroring `$datahead` and field definitions), how should field data types and constraints be validated? → A: JSON schema enums for Omnis data types (kCharacter, kNumber, kDate, etc.) with nested constraint objects (maxLength, precision, etc.)
- Q: For the `.omnisproj` root file schema (representing library-level attributes), what organizational structure should be used for referencing component files? → A: Grouped by component type with relative paths (e.g., `windows: ["windows/main.json"], menus: ["menus/edit.json"]`)

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Import JSON Project to Create Omnis Library (Priority: P1)

An Omnis developer receives a JSON-based project (from version control or a colleague) or creates one manually from templates, and needs to create a working Omnis library from it. They run the import functionality, which reads the `.omnisproj` file, processes all referenced component files, and reconstructs the complete library with all windows, menus, procedures, and relationships intact. For manual creation workflows, developers start with provided template files (.omnisproj, basic window/menu templates) which they customize to build their project structure.

**Why this priority**: Import is the foundation for bootstrapping - it enables both receiving projects from others AND manually creating new projects from templates without needing an existing library. This is critical for team collaboration, version control workflows, and starting new projects.

**Independent Test**: Can be fully tested by taking a previously exported JSON project OR manually created JSON project from templates, running the import function, and verifying that the resulting Omnis library is functional with all components working correctly.

**Acceptance Scenarios**:

1. **Given** a valid JSON project directory with `.omnisproj` root file, **When** the developer initiates import, **Then** a new Omnis library is created with all components correctly instantiated
2. **Given** a project with multiple window definitions and procedure files, **When** import processes the files, **Then** all windows are created with their methods properly attached and executable
3. **Given** a manually created project built from template files, **When** import is executed, **Then** the resulting library contains all defined components and is fully functional
4. **Given** a project where procedure files have been edited directly, **When** import is executed, **Then** the code changes are correctly incorporated into the resulting library methods

---

### User Story 2 - Export Existing Omnis Library to JSON (Priority: P2)

An Omnis developer has an existing Omnis library file and wants to convert it to the new JSON-based project format for version control and collaborative development. They run the export functionality, which analyzes the library and generates a structured directory containing the root `.omnisproj` file and separate JSON files for each component (windows, menus, tables, etc.), with procedure code extracted to individual text files.

**Why this priority**: Export enables developers to transition existing work to the new format for version control and collaboration. While important, it's secondary to import which is required for bootstrapping new projects.

**Independent Test**: Can be fully tested by opening an existing Omnis library, executing the export function, and verifying that all library components are correctly represented in the generated JSON structure with valid schemas.

**Acceptance Scenarios**:

1. **Given** an Omnis library with multiple windows, menus, and files, **When** the developer initiates export, **Then** a complete project directory is created with the `.omnisproj` root file and separate component files maintaining all attributes and relationships
2. **Given** a library with complex window classes containing multiple methods, **When** export is executed, **Then** each window is represented as a JSON file with an ordered array of procedure file paths, and each method is saved as a separate procedure file with valid Omnis code
3. **Given** a library with custom menus and menu hierarchies, **When** export completes, **Then** all menu definitions are preserved in their respective JSON files with correct parent-child relationships and references to menu procedure code

---

### User Story 3 - Validate JSON Schema Compliance (Priority: P3)

An Omnis developer manually edits JSON project files (or uses external tools) and wants to verify that the changes comply with the schema before attempting to import. They run a validation tool that checks all JSON files against their respective schemas and reports any errors or warnings.

**Why this priority**: This enables advanced workflows where developers or tools can directly edit the JSON representation. Validation ensures data integrity before import attempts, preventing corrupted libraries.

**Independent Test**: Can be fully tested by creating various JSON files (valid, invalid, missing required fields, incorrect types) and verifying that the validator correctly identifies all schema violations.

**Acceptance Scenarios**:

1. **Given** a project directory with all valid JSON files, **When** validation runs, **Then** all files pass with no errors or warnings
2. **Given** a window JSON file with a missing required attribute, **When** validation runs, **Then** the specific file and missing attribute are reported with a clear error message
3. **Given** a project with an incorrect file path reference in a component, **When** validation runs, **Then** the broken reference is detected and reported

---

### User Story 4 - Modify Project Structure Externally (Priority: P4)

An Omnis developer wants to use external tools to manage their project - such as renaming files, reorganizing directory structure, or using text editors to modify procedure code. They make changes in the file system and then import the modified project to see their changes reflected in the Omnis library.

**Why this priority**: This enables modern development workflows including external editors, search tools, and automation scripts. It's lower priority because export/import must work first.

**Independent Test**: Can be fully tested by exporting a project, making specific file system changes (renaming procedures, moving files, editing code), and verifying that import correctly incorporates all changes.

**Acceptance Scenarios**:

1. **Given** an exported project, **When** a developer renames a procedure file and updates the reference in the parent window JSON, **Then** import creates the library with the renamed procedure correctly attached
2. **Given** procedure code files, **When** a developer edits code using a text editor and saves changes, **Then** import incorporates the modified code into the library
3. **Given** a project structure, **When** component files are reorganized into subdirectories and paths in `.omnisproj` are updated, **Then** import successfully reconstructs the library from the new structure

---

### Edge Cases

- What happens when an Omnis library contains custom attributes or extensions not covered by the schema? → System should log warnings for unrecognized attributes but continue processing known attributes.
- How does the system handle version mismatches between the Omnis Studio version that exported a project and the version attempting to import it? → Import should include version compatibility checks with clear error messages if versions are incompatible.
- What happens when a procedure file referenced in a component JSON does not exist or has been deleted? → Import reports error and leaves component partially imported; developer must add missing file or remove reference.
- How does the system handle circular dependencies between components? → System should detect circular dependencies during import validation and report them as errors with the dependency chain identified.
- What happens when importing a project that references external libraries or shared components? → Import fails with clear error message indicating external library references are not supported; all components must be self-contained.
- How does the system handle binary data or resources embedded in Omnis components? → Binary resources are stored as separate files (PNG, ICO, etc.) in a resources directory with relative path references in JSON.
- What happens when concurrent users export/import overlapping components in a shared project directory?
- How does the system handle Omnis libraries with extremely large numbers of components (thousands of windows/menus)?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST define a root `.omnisproj` JSON file that contains all writable library-level attributes and references to all component files
- **FR-001a**: The `.omnisproj` root file MUST organize component references grouped by type with relative paths (e.g., `windows: ["windows/main.json"], menus: ["menus/edit.json"]`), mirroring Omnis' internal `$formats` organization by type and enabling clean version control diffs and partial imports
- **FR-002**: System MUST define separate JSON schemas for each Omnis 7 component type (windows, menus, tables/files, reports, searches)
- **FR-002a**: System MUST represent nested object collections (like `$objs`, `$bobjs`, `$fvars` groups from Format attributes) using dedicated schema object types with strongly-typed arrays of children (e.g., `fields: Field[]`, `buttons: Button[]`), mirroring Omnis' internal attribute structure
- **FR-003**: System MUST support schema inheritance where common attributes across component types are defined in shared base schemas
- **FR-004**: System MUST represent each window or menu as a JSON file containing its attributes and an ordered array of procedure entries, where each entry contains metadata (procedure name, attributes) and a file path to the procedure code file
- **FR-005**: System MUST store each procedure's code in a separate text file containing pure Omnis programming language code
- **FR-005a**: System MUST store binary resources (images, icons, custom resources) as separate files in their native formats with relative path references in component JSON files
- **FR-005b**: System MUST represent complex UI layouts (window field positions, sizes, z-order) as structured JSON with explicit coordinate and layout properties for each UI element, avoiding opaque binary representations; this ensures layouts are human-readable, diff-friendly, and editable
- **FR-006**: System MUST provide an export function accessible via menu commands in the Omnis 7 library that converts an existing Omnis library to the JSON project format
- **FR-007**: System MUST provide an import function accessible via menu commands in the Omnis 7 library that converts a JSON project back into an Omnis library file
- **FR-007a**: System MUST provide minimal template files (.omnisproj root file, basic window/menu templates) that developers can copy and customize to bootstrap new projects manually
- **FR-008**: System MUST preserve all functional behavior during export-import round trips (data integrity, method execution, UI layout, etc.)
- **FR-009**: System MUST preserve component relationships and dependencies (window inheritance, menu attachments, schema references, etc.)
- **FR-009a**: System MUST NOT support external library references in the JSON format; all components must be self-contained within the project structure
- **FR-010**: System MUST validate all JSON files against their respective schemas during import
- **FR-010a**: Schema validation MUST strictly enforce all required fields and data types, but MUST allow unknown fields with warnings to support forward compatibility with future schema versions
- **FR-011**: System MUST maintain the order of procedures as specified in the ordered array within component JSON files
- **FR-012**: System MUST handle all Omnis data types and attributes that can be set programmatically
- **FR-012a**: System MUST validate table/file field data types using JSON schema enums for Omnis data types (kCharacter, kNumber, kDate, kBoolean, etc.) with nested constraint objects for type-specific validations (maxLength for character fields, precision/scale for numeric fields, etc.), mirroring Omnis internal field definition structure
- **FR-013**: System MUST provide clear error messages when schema validation fails, including file path, line number, and specific validation error
- **FR-013a**: When import fails partway through, system MUST leave partially imported components in the library and provide a detailed error report indicating which components failed and why, allowing developers to manually fix issues and retry
- **FR-014**: System MUST support relative file paths in all component references to enable project portability
- **FR-015**: System MUST handle special characters and encoding in procedure code files using UTF-8 with BOM encoding for maximum compatibility with text editors and version control systems
- **FR-016**: System MUST preserve component metadata (creation date, modification date, author information) in JSON files, relying on external version control systems (such as Git) for version history tracking
- **FR-017**: System MUST exclude read-only and calculated attributes from JSON files, storing only writable attributes that can be set during import; EXCEPTION: creation date and modification date metadata MUST be stored for human reference but are not re-applied during import (runtime-generated values like `$ident`, `$disksize` are excluded)
- **FR-018**: System MAY optionally export table/file data records to separate data files (JSON or CSV format), and import MUST support creating tables/files without data (structure-only import)

### Key Entities

- **OmnisProject**: Root entity representing the entire library, contains library-level attributes, project settings, and references to all component files
- **Component**: Base entity for all Omnis 7 components (windows, menus, tables/files, reports, searches), contains common attributes like name, description, and procedure references
- **Window**: Specialized component representing an Omnis window class, contains layout information, field definitions, and references to window procedure files
- **Menu**: Specialized component representing an Omnis menu, contains menu structure, menu items, and references to menu command procedures
- **File**: Specialized component representing an Omnis 7 table/file (data structure definition), contains field definitions, indexes, and references to file procedures
- **Report**: Specialized component representing an Omnis 7 report, contains report layout, sections, fields, and references to report procedures
- **Search**: Specialized component representing an Omnis 7 search format, contains search criteria definitions and references to search procedures
- **ProcedureFile**: Text file containing Omnis programming language code for a specific method or procedure
- **ResourceFile**: Binary file (image, icon, or other resource) stored in native format with references from component JSON files
- **Schema**: JSON Schema definition files that define the structure and validation rules for each component type

### Compatibility Requirements

- **Omnis Version**: Target Omnis 7 exclusively - the format represents only Omnis 7 components, attributes, and programming language features (version metadata stored in `.omnisproj`)
- **Schema Version**: Include a schema version identifier in all JSON files to support format evolution and backward compatibility
- **Round-Trip**: All functional attributes, relationships, and code must be preserved exactly through export-import cycles; any loss of functionality or data corruption is considered a critical defect

### Assumptions

- **Delivery Mechanism**: The export/import functionality will be delivered as an Omnis 7 library with menu commands that developers install and run from within the Omnis environment. This provides seamless integration with the Omnis workflow.
- **Data Handling**: The JSON format focuses primarily on application structure and code. Data export is optional - tables/files can be exported with or without their data records. Import always works structure-only; data can be loaded separately using standard Omnis data import tools. This aligns with version control best practices where application code and production data are managed separately.
- **Character Encoding**: UTF-8 with BOM will be used for all procedure code text files, ensuring broad compatibility with modern text editors and version control systems. Any conversion from Omnis internal encoding will be handled transparently during export/import.
- **Version Control**: The JSON format will store current metadata (creation date, modification date, author) but will not include embedded version history. Version history tracking is delegated to external version control systems (Git, SVN, etc.), following standard modern development practices.
- **Attribute Scope**: Only writable attributes will be included in JSON files. Read-only and calculated attributes will be excluded to maintain clean, editable project files and will be recalculated during import as needed.
- **Schema Evolution**: The format will include version identifiers to support future enhancements while maintaining backward compatibility for older project files. Unknown fields in newer schema versions will generate warnings but not block import.
- **File Organization**: Components will be organized in a logical directory structure (e.g., `windows/`, `menus/`, `tables/`, `resources/`) with relative paths to support project portability across different systems.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Developers can export any existing Omnis library to JSON format and import it back with 100% functional equivalence (all features work identically)
- **SC-002**: All component attributes that are writable in Omnis Studio are correctly represented in the JSON format and preserved through round-trip operations
- **SC-003**: Procedure code files can be edited in any text editor and changes are correctly incorporated when the project is imported
- **SC-004**: Validation of a JSON project against schemas completes in under 5 seconds for projects with up to 500 components
- **SC-005**: Export of a medium-complexity library (100 windows, 50 menus, 20 files, 200 procedures) completes in under 30 seconds
- **SC-006**: Import of a JSON project recreates a working Omnis library with all relationships and dependencies intact
- **SC-007**: Schema validation identifies and reports all schema violations with clear, actionable error messages
- **SC-008**: The JSON format is human-readable and can be effectively reviewed in standard diff tools for version control
