# Feature Specification: Omnis 7 Modernization Platform

**Feature Branch**: `001-omnis-modernization`  
**Created**: 2026-02-17  
**Status**: Draft  
**Input**: User description: "We're building a system to convert legacy Omnis 7 programs into multiple modern target platforms, WinForms, Angular, WPF, Blazor, etc. We will only be targeting WinForms for the first phase, but the architecture should be extensible."

---

## Overview

A platform that automates the migration of legacy Omnis 7 applications to modern UI frameworks, beginning with WinForms. The system parses existing Omnis 7 libraries, represents them as structured interchange data, and generates equivalent applications for a target platform—backed by a runtime library that recreates Omnis semantics on that platform.

## Clarifications

### Session 2026-02-17

- Q: What SQL interface does the Windows Desktop Core runtime expose to generated code? → A: Abstract SQL interface in Windows Desktop Core; concrete provider plugged in at startup (engine-agnostic).
- Q: How are method bodies represented in the `.omnisproj` JSON schema? → A: Array of raw source strings, one element per line (preserves line indexing for grammar error reporting).
- Q: How is code generation invoked by a developer? → A: CLI tool backed by a reusable library — CLI for developer workflow, library for programmatic use.
- Q: What does the generator emit in place of an untranslatable Omnis construct? → A: A compilable stub that throws `NotImplementedException` at runtime, with an inline comment identifying the original Omnis construct and source location.
- Q: How are UI control types encoded in the `.omnisproj` schema? → A: Fixed enum of known Omnis 7 control types; unrecognized types preserved as a raw string and treated as untranslatable (triggers the NotImplementedException stub path).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Import omnisproj to Omnis Library (Priority: P1)

A developer has a `.omnisproj` JSON file (representing an Omnis library, such as the export program itself or the demo application) and runs the Omnis import program. The program reads the JSON and constructs a fully functional Omnis library inside Omnis Studio.

**Why this priority**: The import program must exist first to bootstrap the entire system. The export program is itself built as a hand-authored `.omnisproj` that must be imported into Omnis before any library can be exported. Without import, nothing can be brought into Omnis—including the export program or the demo library.

**Independent Test**: A hand-authored `.omnisproj` representing a small but complete Omnis library (with windows, methods, and variables) is imported; the resulting Omnis library can be opened and its contents verified against the source JSON.

**Acceptance Scenarios**:

1. **Given** a valid `.omnisproj` JSON file describing windows, menus, methods, and global variables, **When** the import program is run in Omnis, **Then** a new Omnis library is created containing all described objects with correct names, types, and properties.
2. **Given** a `.omnisproj` representing the export program itself, **When** imported, **Then** the resulting Omnis library contains a runnable export program (bootstrapping complete).
3. **Given** a `.omnisproj` representing the demo application, **When** imported, **Then** the resulting Omnis library is functionally equivalent to the original demo.
4. **Given** an invalid or corrupt `.omnisproj` file, **When** the import program attempts to load it, **Then** the user receives a descriptive error message and no partial library is created.
5. **Given** a `.omnisproj` with a schema version the import program does not recognize, **When** imported, **Then** the import program reports the version mismatch rather than silently producing a malformed library.

---

### User Story 2 - Export Omnis Library to JSON (Priority: P2)

A developer with an existing Omnis 7 library runs the Omnis export program against their library. The program produces a structured JSON project (`.omnisproj`) that faithfully represents the library's windows, menus, classes, methods, SQL queries, and global variables.

**Why this priority**: After the import program exists and has been used to bootstrap the export program into Omnis, the export program can be run to produce `.omnisproj` files for any library—including the demo application.

**Independent Test**: The export program can be run against a known Omnis 7 library; the resulting `.omnisproj` JSON file can be inspected to confirm all windows, classes, methods, and SQL queries are present and structurally correct.

**Acceptance Scenarios**:

1. **Given** an Omnis 7 library with multiple windows, menus, classes, and SQL query definitions, **When** the export program is run, **Then** a valid `.omnisproj` JSON file is produced containing every window, menu, class, method, and SQL definition.
2. **Given** a `.omnisproj` produced by the export program, **When** the import program is run on it, **Then** a new Omnis library is created that is functionally equivalent to the original (round-trip verified).
3. **Given** an Omnis library with global variables and session state constructs, **When** exported, **Then** all global variable definitions appear in the JSON with correct names and data types.
4. **Given** an Omnis library containing unsupported constructs, **When** exported, **Then** the export program reports those constructs as warnings and exports everything else correctly.

---

### User Story 3 - Parse Omnis Programs with ANTLR4 Grammar (Priority: P3)

A tooling engineer loads an Omnis method body (extracted from a `.omnisproj`) into the parser. The ANTLR4 grammar correctly produces a parse tree for any syntactically valid Omnis 7 program construct, including control flow, calculations, SQL embeds, and window manipulation commands.

**Why this priority**: Code generation cannot happen without a reliable parse tree. The grammar must be validated against a broad corpus of real-world Omnis code before generation work begins.

**Independent Test**: A test suite of representative Omnis method bodies (covering all major language constructs) is run through the parser; all cases parse without errors and produce correct parse trees.

**Acceptance Scenarios**:

1. **Given** an Omnis method body containing conditional logic, loops, and assignments, **When** parsed, **Then** the resulting parse tree correctly represents every statement, branch, and expression.
2. **Given** an Omnis method using SQL query commands (e.g., `Do SQL`, `Prepare SQL`), **When** parsed, **Then** SQL constructs appear as distinct, navigable nodes in the parse tree.
3. **Given** an Omnis method with window manipulation commands (open window, close window, set field value), **When** parsed, **Then** these commands are correctly identified with their arguments.
4. **Given** a syntactically invalid Omnis method body, **When** parsed, **Then** the parser reports the error location and does not silently produce a partial tree.
5. **Given** the test suite after any grammar change, **When** all tests are run, **Then** all previously passing cases continue to pass (regression-free grammar).

---

### User Story 4 - Core Code Generation Framework (Priority: P4)

An engineer has a loaded `.omnisproj` object model with attached parse trees. They invoke the core code generation framework, which traverses the model and produces platform-independent output—structured code constructs (statements, expressions, declarations) that can be rendered by any registered target platform emitter. The framework defines the extensibility contracts; it does not produce WinForms-specific output itself.

**Why this priority**: The core framework is the foundation on which every target platform (WinForms, WPF, Blazor, Angular) is built. Building it before any specific target locks in the right seams: a platform-neutral traversal pipeline, a target adapter interface, and a translation reporting mechanism. This ensures the WinForms target is an implementation of the framework rather than a one-off.

**Independent Test**: A test harness drives the framework against a representative set of parsed `.omnisproj` object models and asserts that the correct abstract code constructs are produced for each Omnis construct—without requiring any target platform to be registered.

**Acceptance Scenarios**:

1. **Given** a loaded object model with parse trees attached, **When** the core framework traverses it, **Then** every Omnis method, window, and variable produces a corresponding abstract code construct with no target-platform logic involved.
2. **Given** an Omnis construct the framework cannot translate, **When** traversal encounters it, **Then** the framework records a translation warning with the source location and continues rather than aborting.
3. **Given** the core framework with no target platform registered, **When** traversal runs, **Then** it completes without error—confirming the framework is decoupled from any specific emitter.
4. **Given** a target platform adapter registered with the framework, **When** traversal runs, **Then** the adapter's interface methods are called with the correct abstract constructs for each Omnis object.
5. **Given** the framework's target adapter interface, **When** a second independent adapter is implemented and registered, **Then** both adapters can be exercised against the same object model without any change to the framework.

---

### User Story 5 - WinForms Target and Runtime (Priority: P5)

A developer registers the WinForms emitter with the core code generation framework and points it at a `.omnisproj`. The framework drives the WinForms emitter to produce a buildable WinForms solution that opens the same windows, runs the same business logic, and issues the same SQL queries as the original Omnis application. The WinForms runtime library (backed by the shared Windows Desktop Core) satisfies all Omnis-specific calls at runtime.

**Why this priority**: This is the core MVP deliverable. It proves end-to-end correctness of the entire pipeline and delivers immediate value for WinForms customers.

**Independent Test**: The demo Omnis program (see Story 7) is exported, parsed, and code-generated to WinForms via the framework. The resulting solution compiles and the application opens, navigates windows, and executes SQL queries correctly.

**Acceptance Scenarios**:

1. **Given** a `.omnisproj` with multiple windows, **When** the WinForms emitter runs via the framework, **Then** each Omnis window produces a corresponding WinForms Form with matched controls and layout.
2. **Given** an Omnis method body with conditional logic and SQL commands, **When** code is generated, **Then** the WinForms output compiles without errors and exhibits identical runtime behavior.
3. **Given** Omnis global variable usage, **When** code is generated, **Then** the generated code stores and retrieves values using the WinForms runtime library's global variable mechanism.
4. **Given** an Omnis application that opens child windows and passes parameters, **When** code is generated, **Then** the WinForms application correctly opens and closes Forms with the same parameter-passing semantics.
5. **Given** the generated WinForms solution, **When** built by a developer without knowledge of the Omnis runtime, **Then** it compiles and runs using only the included WinForms runtime library reference.
6. **Given** the Windows Desktop Core library and the WinForms runtime adapter, **When** a second adapter (e.g., WPF stub) is implemented against the same core, **Then** zero changes to the core library or the code generation framework are required.

---

### User Story 7 - Real-World Demo Omnis Program (Priority: P7)

A stakeholder wants to demonstrate the full pipeline end-to-end. A purpose-built demo Omnis 7 application—containing multiple windows, navigation, SQL CRUD operations, menus, and global variable usage—can be exported, code-generated to WinForms, and run as a functioning WinForms application.

**Why this priority**: The demo validates the entire platform under realistic conditions and serves as the primary evaluation artifact.

**Independent Test**: The demo application is exported to `.omnisproj`, code-generated to WinForms, compiled, and executed; a reviewer can navigate all windows and perform all database operations without errors.

**Acceptance Scenarios**:

1. **Given** the demo Omnis program, **When** exported to `.omnisproj`, **Then** all windows, menus, SQL queries, and global variables are present in the JSON.
2. **Given** the exported demo `.omnisproj`, **When** code-generated to WinForms via the framework, **Then** the generated solution compiles with zero errors.
3. **Given** the compiled WinForms demo, **When** run by a reviewer, **Then** they can open each window, execute each SQL query, and navigate through all menus—matching the behavior of the original Omnis application.

---

### Edge Cases

- What happens when an Omnis library contains unsupported language constructs (e.g., Omnis-specific plugins or third-party DAMs)? The framework records a translation warning and emits a compilable stub throwing `NotImplementedException` with a comment naming the unsupported construct; the generated solution always compiles regardless of how many stubs are present.
- What happens when a `.omnisproj` file references Omnis objects that were not exported (e.g., missing class references)? The importer/generator must detect broken references and report them clearly.
- What happens when a `.omnisproj` contains a control whose type is not in the known enum? The control is treated as untranslatable: the schema preserves the raw type string for round-trip fidelity, the emitter records a translation warning, and a `NotImplementedException` stub is emitted in the generated code.
- What happens when an Omnis method is empty or contains only comments? The parser and generator must handle these gracefully without errors.
- What happens when the SQL embedded in an Omnis method is dynamically constructed at runtime? The generator must recognize this pattern and flag it for manual review rather than generating incorrect static SQL.
- What happens when Omnis global variable names conflict with reserved keywords in the target language? The runtime and generator must apply a deterministic renaming strategy.

---

## Requirements *(mandatory)*

### Functional Requirements

**Omnis JSON Framework**

- **FR-001**: The import program MUST reconstruct a functionally equivalent Omnis library from a valid `.omnisproj` file, creating all described windows, menus, methods, variables, and SQL definitions.
- **FR-002**: The import program MUST be bootstrappable—the export program itself MUST be distributable as a `.omnisproj` file that the import program can load into Omnis Studio.
- **FR-003**: The import program MUST report a schema version mismatch with a descriptive error rather than silently producing a malformed library.
- **FR-004**: The export program MUST produce a `.omnisproj` JSON file containing all window formats, menu formats, file formats, report formats, library variables, and format variables from the source Omnis 7 library. Procedure bodies MUST be serialized as an ordered JSON array of raw source strings, one element per line, preserving original line order and content exactly (including `Parameter`, `Local variable`, and `Format variable` declaration commands). Each procedure MUST record both its canonical number (0–500) and its label.
- **FR-005**: A round-trip (export → import) MUST preserve all named objects, their properties, and method bodies without data loss.
- **FR-006**: The export program MUST report unsupported or unrepresentable constructs as warnings rather than silently omitting them.

**ANTLR4 Grammar**

- **FR-007**: The grammar MUST accept as input the concatenated lines of a method body's source array (joined with newlines), and MUST parse all Omnis 7 language constructs present in the demo application, including: assignments, conditionals (`If/Else/End If`), loops (`For`, `While`, `Loop`), procedure calls, SQL commands, window commands, menu commands, and arithmetic/logical expressions. Error messages MUST reference the original 1-based line index within the array.
- **FR-008**: The grammar MUST produce a parse tree that distinguishes SQL statements, control flow structures, window manipulation commands, and expression nodes as first-class, navigable tree nodes.
- **FR-009**: The grammar test suite MUST include at least one test case per major language construct, and all tests MUST pass before the grammar is considered stable.
- **FR-010**: The grammar MUST produce actionable error messages including line and column location for invalid input.

**C# Tooling — omnisproj Access & Parsing**

- **FR-011**: The C# tooling MUST provide a library for loading a `.omnisproj` file into an in-memory object model representing all exported Omnis objects.
- **FR-012**: The C# tooling MUST invoke the ANTLR4 parser on each method body and attach the resulting parse tree to the corresponding object model node.
- **FR-013**: The object model MUST expose a traversal API (visitor or iterator pattern) sufficient for code generation.
- **FR-013a**: The C# tooling MUST be delivered as both a reusable library and a CLI tool. The CLI MUST accept a `.omnisproj` path and a target platform identifier, invoke the core generation framework, and write the generated solution to a specified output directory. The library API MUST expose the same capabilities programmatically for use by other tools or future IDE integrations.

**Core Code Generation Framework**

- **FR-014**: The framework MUST define a platform-neutral target adapter interface that any emitter (WinForms, WPF, Blazor, Angular) implements to receive abstract code constructs during traversal.
- **FR-015**: The framework MUST traverse the object model and invoke the registered adapter for every Omnis construct (windows, methods, controls, variables, SQL definitions) in a defined, deterministic order.
- **FR-016**: The framework MUST record a translation warning with source location for any Omnis construct it cannot map to an abstract construct, and MUST continue traversal rather than aborting. In the generated output, each untranslatable construct MUST be replaced by a compilable stub that throws `NotImplementedException` at runtime and includes an inline comment identifying the original Omnis construct and its source location in the `.omnisproj`.
- **FR-017**: The framework MUST produce a translation report summarising all warnings after traversal completes.
- **FR-018**: The framework MUST allow a second adapter to be implemented and exercised against the same traversal pipeline without any modification to the framework itself.

**WinForms Target and Runtime**

- **FR-019**: The WinForms emitter MUST implement the core framework's target adapter interface and produce a compilable WinForms solution for any `.omnisproj` validated against the grammar.
- **FR-020**: Each Omnis window format MUST map to a WinForms Form. Each field control MUST map to a WinForms control of appropriate type using the `OmnisFieldType` enum (`Entry`→TextBox, `Display`→Label, `Pushbutton`→Button, `Check box`→CheckBox, `Radio button`→RadioButton, `List`→ListBox, `Combo Box`→ComboBox, `Table`→DataGridView, `Picture`→PictureBox, `Popup menu`→ContextMenuStrip, and so on). Controls whose `type` value is `Unknown` MUST be treated as untranslatable: a `NotImplementedException` stub is emitted and a translation warning is recorded.
- **FR-021**: Generated code MUST call into the WinForms runtime library for all Omnis-specific behaviors (window lifecycle, global variable access, SQL execution, menu construction).
- **FR-022**: A platform-neutral Windows Desktop Core library MUST encapsulate shared behaviors: global variable store, session/application state, and common utility functions. SQL access MUST be exposed through an abstract, engine-agnostic query/command interface; a concrete provider (e.g., ODBC, ADO.NET driver) is registered at application startup and is not hardcoded in the core library.
- **FR-023**: The WinForms runtime library MUST implement a defined runtime adapter interface, delegating shared behavior to the Windows Desktop Core library.
- **FR-024**: The runtime adapter interface MUST be designed so that a WPF or other Windows Desktop runtime can be created by implementing only the interface, without modifying the core library.
- **FR-025**: The runtime library MUST provide equivalents for at minimum: open window, close window, set/get field value, store/retrieve global variable, execute SQL query, and navigate menu.

**Demo Application**

- **FR-026**: The demo Omnis 7 application MUST include: at least 5 distinct windows, at least one parent-child window relationship, at least 3 distinct SQL CRUD operations, at least one multi-level menu, and at least 3 global variables used across windows.
- **FR-027**: The demo application MUST successfully complete the full pipeline: export → parse → core framework traversal → WinForms emitter → compile → run as WinForms.

### Key Entities

- **OmnisLibrary**: The top-level container of an Omnis 7 library; has a name, format version, and collections of format objects and library variables.
- **WindowFormat**: An Omnis window definition; has a name, properties (position, size, title, modal), format variables (instance-scoped), a collection of fields, background objects, and numbered procedures.
- **MenuFormat**: An Omnis menu definition; has a name, format variables, and numbered procedures. Procedures 1–20 are menu items (empty label = divider). The `STARTUP` menu has special auto-install semantics.
- **FileFormat**: An Omnis data dictionary object; defines typed fields mapped to a SQL table (or memory-only). Used to declare the shape of result sets and Omnis data file records. No SQL is stored at library level—all SQL is embedded in procedure bodies.
- **ReportFormat**: An Omnis report definition; treated as untranslatable (preserved as a stub with raw procedure source for round-trip fidelity).
- **SearchFormat**: A named record filter definition. Contains an ordered list of rows; each row specifies a file format field, a comparison mode (`=`, `>`, `<`, `Begins`, `Contains`, `CAL`, `AND`, `OR`), and a value/expression. Activated at runtime via `Set search name` or `Prompt for search format` in procedure code. Stored as pure data—no procedures.
- **Field/Control**: A UI element within a window; has a number (1–500, determines tab order), an optional name, and a `type` drawn from the fixed `OmnisFieldType` enum (`Entry`, `Display`, `Check box`, `Radio button`, `Pushbutton`, `Button area`, `List`, `Picture`, `Popup menu`, `Dropdown list`, `Popup list`, `Combo Box`, `Table`, `External area`). Unrecognized types are preserved as a raw string and treated as untranslatable.
- **Procedure**: A numbered (0–500) Omnis procedural unit within a format object. The number is the canonical identifier; the label is the programmer-assigned name. Procedure 0 is the initialization procedure. Bodies are stored as ordered arrays of raw source strings; `Parameter`, `Local variable`, and `Format variable` declaration commands appear verbatim as the first lines of the body.
- **LibraryVariable**: A named variable declared at library scope; persists for the lifetime of the library session (analogous to application globals in other languages).
- **FormatVariable**: A named variable declared at format scope; one instance per open window or menu (analogous to instance variables of a class).
- **ParseTree**: The ANTLR4-produced structural representation of a single procedure body; attached to its `OmnisProcedure` in the object model.
- **RuntimeAdapter**: The interface that each target platform runtime must implement; defines the contract for window, variable, SQL, and menu operations.
- **GeneratedSolution**: The output artifact—a folder structure containing all code files and project files required to build the target application.

### Compatibility Requirements

- **Omnis Version**: Omnis 7 (legacy source language); Omnis Studio 10+ is the host environment used to run the export/import programs
- **Schema Version**: `.omnisproj` schema v1.0 for MVP; schema must be versioned to support future evolution
- **Round-Trip**: All format objects, procedures, variables, and file/report formats must survive a full export → import cycle without loss or corruption

---

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A developer with no prior knowledge of the Omnis codebase can export a library, run the CLI code generation tool against the resulting `.omnisproj`, and have a compiling WinForms solution in under 30 minutes on a clean machine.
- **SC-002**: 100% of the demo application's windows, menus, and SQL operations are successfully represented in the generated WinForms application.
- **SC-003**: The ANTLR4 grammar test suite achieves 100% pass rate across all hand-authored test cases covering the required language constructs before code generation work begins.
- **SC-004**: A round-trip export → import cycle for the demo application produces a library with zero missing objects or method body changes, verified by automated comparison.
- **SC-005**: A new target platform emitter (e.g., WPF stub) can be implemented by satisfying only the core framework's adapter interface, with zero changes to the framework, grammar, parser, or object model—verified by the stub compiling and running traversal against a sample `.omnisproj`.
- **SC-006**: The generated solution MUST compile successfully regardless of untranslatable constructs; every such construct produces exactly one translation warning in the report and exactly one `NotImplementedException` stub in the output. No untranslatable construct silently produces incorrect compilable behavior.
- **SC-007**: The generated WinForms demo application compiles and passes a functional walkthrough (all windows open, all SQL operations execute, all menus navigate) on a clean machine with only the runtime library as a dependency.

---

## Assumptions

- Omnis Studio 10+ is available in the development environment for running the export/import programs.
- The `.omnisproj` JSON schema will be designed and documented as part of this feature (no pre-existing schema exists).
- WinForms (.NET 10 LTS) is the sole target platform for the MVP; other platforms are architectural concerns only in this phase.
- SQL connectivity in the generated WinForms application uses the Windows Desktop Core's abstract SQL interface; the concrete database provider (matching the source Omnis application's backend) is configured at startup. No DB migration is in scope.
- The demo Omnis program will be purpose-built for this project; migrating an existing customer application is out of scope for MVP.
- Omnis 7 `.lbs` binary library files will be loaded into Omnis Studio for export; binary parsing of `.lbs` files outside of Omnis is out of scope.
- Code generation produces human-readable, maintainable output (not obfuscated or minified).
- Layout fidelity (pixel-perfect control placement) is a best-effort goal; exact reproduction of Omnis window dimensions and fonts is not guaranteed.

---

## Out of Scope (MVP)

- Angular, WPF, Blazor, and all non-WinForms target platforms (architecture supports them; implementation is deferred).
- Migration of Omnis 4D/Omnis 5/Omnis 6 applications (Omnis 7 only).
- Direct binary parsing of Omnis `.lbs` files outside of the Omnis runtime.
- Database schema migration or query optimization.
- Automated layout testing / visual regression testing of generated UI.
- Omnis plug-in or external component support.
