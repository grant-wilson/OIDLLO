# Tasks: Omnis 7 Modernization Platform

**Branch**: `001-omnis-modernization` | **Date**: 2026-02-17
**Input**: Design documents from `specs/001-omnis-modernization/`
**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md) | **Data Model**: [data-model.md](data-model.md)

**Format**: `- [ ] [ID] [P?] [Story?] Description with file path`
- **[P]**: Parallelizable (different files, no blocking dependencies on in-flight tasks)
- **[Story]**: User story label (US1–US6); omitted in Setup and Foundational phases

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Create the multi-project C# solution structure and Omnis program scaffolding. No code logic yet — just skeletons that compile.

- [X] T001 Create C# solution file `src/OIDLLOTooling.sln` with all 8 project references
- [X] T002 [P] Create `src/Core.Models/Core.Models.csproj` targeting `net10.0` with no external dependencies
- [X] T003 [P] Create `src/Core.Grammar/Core.Grammar.csproj` targeting `net10.0`; add `Antlr4.Runtime.Standard 4.13.1` NuGet reference
- [X] T004 [P] Create `src/Core.Parser/Core.Parser.csproj` targeting `net10.0`; add project reference to `Core.Models` and `Core.Grammar`
- [X] T005 [P] Create `src/Core.CodeGen/Core.CodeGen.csproj` targeting `net10.0`; add project reference to `Core.Models`
- [X] T006 [P] Create `src/Targets.WinForms/Targets.WinForms.csproj` targeting `net10.0-windows`; add project references to `Core.CodeGen` and `Core.Models`; add `Microsoft.CodeAnalysis.CSharp` NuGet reference
- [X] T007 [P] Create `src/Runtime.Core/Runtime.Core.csproj` targeting `net10.0`; no WinForms references; `System.Data` available via BCL
- [X] T008 [P] Create `src/Runtime.WinForms/Runtime.WinForms.csproj` targeting `net10.0-windows`; add project reference to `Runtime.Core`; add `System.Windows.Forms` reference
- [X] T009 [P] Create `src/CLI/CLI.csproj` targeting `net10.0`; add project references to `Core.Parser`, `Core.CodeGen`, `Targets.WinForms`; add `Spectre.Console.Cli` NuGet reference; configure as `dotnet tool`
- [X] T010 [P] Create MSTest test projects: `tests/Core.Grammar.Tests/`, `tests/Core.Parser.Tests/`, `tests/Core.CodeGen.Tests/`, `tests/Targets.WinForms.Tests/` — each targeting `net10.0`, referencing `Microsoft.Testing.Platform` and `MSTest.TestFramework`, added to solution
- [X] T011 [P] Create `omnis/import/` and `omnis/export/` directory scaffolding with placeholder `README.md` files
- [X] T012 [P] Create `demo/OmnisDemo/` and `demo/OmnisDemo.Generated/` directories; add `demo/OmnisDemo.Generated/` to `.gitignore`
- [X] T013 [P] Create `.editorconfig` at repo root enforcing: `indent_size = 2`, `end_of_line = lf`, `charset = utf-8` for `.json`; standard C# settings for `.cs`
- [X] T014 Add `contracts/omnisproj-schema-v1.0.json` (already exists in `specs/`) as a linked build item in `Core.Parser.csproj` so it is copied to output; verify it builds

**Checkpoint**: `cd src ; dotnet build OIDLLOTooling.sln` produces zero errors (empty projects compile).

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: The JSON schema, Core.Models IR types, and `ITargetEmitter` interface are shared foundations. ALL user story phases depend on these being stable before work begins.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

### 2a — JSON Schema & Contracts

- [X] T015 [P] Copy `specs/001-omnis-modernization/contracts/omnisproj-schema-v1.0.json` to `contracts/omnisproj-schema-v1.0.json` at repo root; wire into `Core.Parser` as embedded resource
- [X] T016 [P] Add `JsonSchema.Net` NuGet reference to `Core.Parser.csproj`; create `src/Core.Parser/OmnisProjValidator.cs` with `Validate(string jsonPath) -> ValidationResult` using the embedded schema
- [X] T017 [P] Add `JsonSchema.Net` NuGet reference to `CLI.csproj`; surface validation errors in the `validate` command

### 2b — Core.Models IR Types

- [X] T018 Create `src/Core.Models/OmnisFieldType.cs` — `enum OmnisFieldType` with 14 values matching schema `$defs/FieldType` (`Entry`, `Display`, `CheckBox`, `RadioButton`, `Pushbutton`, `ButtonArea`, `List`, `Picture`, `PopupMenu`, `DropdownList`, `PopupList`, `ComboBox`, `Table`, `ExternalArea`) plus `Unknown`
- [X] T019 [P] Create `src/Core.Models/OmnisBounds.cs` — `record OmnisBounds(int X, int Y, int Width, int Height)`
- [X] T020 [P] Create `src/Core.Models/OmnisVariable.cs` — `record OmnisVariable` with `Name`, `OmnisType`, `DefaultValue?`, `VariableScope` enum (`Library`, `Format`, `Local`, `Parameter`)
- [X] T021 Create `src/Core.Models/OmnisField.cs` — `record OmnisField` with `Number` (int 1–500), `Name?`, `FieldType` (OmnisFieldType), `RawType?`, `Bounds?`, `Label?`, `MenuName?` (depends on T018, T019)
- [X] T021b [P] Create `src/Core.Models/OmnisBackgroundObject.cs` — `enum BackgroundObjectType` (`Text`, `Rectangle`, `RoundedRectangle`, `Circle`, `Line`, `Unknown`) + `record OmnisBackgroundObject` with `Type`, `Text?`, `Bounds?`
- [X] T022 Create `src/Core.Models/ParseError.cs` — `record ParseError(int Line, int Column, string Message)`
- [X] T023 Create `src/Core.Models/OmnisProcedure.cs` — `record OmnisProcedure` with `Number` (int 0–500), `Label` (string), `SourceLines` (IReadOnlyList<string>; includes Parameter/Local variable/Format variable declaration commands verbatim), `ParseTree?`, `ParseErrors` (depends on T022)
- [X] T024 Create `src/Core.Models/OmnisWindow.cs` — `record OmnisWindow` with `Name`, `Title`, `Bounds?`, `IsModal`, `IsPalette`, `FormatVariables` (IReadOnlyList<OmnisVariable> scope=Format), `Fields`, `BackgroundObjects`, `Procedures` (depends on T021, T021b, T023)
- [X] T024b [P] Create `src/Core.Models/OmnisMenuItem.cs` — `record OmnisMenuItem` with `Number` (int 1–20), `Label` (string), `IsDivider` (bool), `Procedure` (OmnisProcedure) — derived view of menu procedures 1–20
- [X] T024c Create `src/Core.Models/OmnisMenu.cs` — `record OmnisMenu` with `Name`, `IsStartup` (bool), `FormatVariables`, `Procedures` (full list), `MenuItems` (derived IReadOnlyList<OmnisMenuItem>; depends on T024b, T023)
- [X] T025 [P] Create `src/Core.Models/OmnisFileFormatField.cs` — `record OmnisFileFormatField` with `Name`, `OmnisType`, `SqlColumnName` (defaults to Name)
- [X] T026 [P] Create `src/Core.Models/OmnisFileFormat.cs` — `record OmnisFileFormat` with `Name`, `SqlTableName?`, `IsMemoryOnly`, `Fields` (IReadOnlyList<OmnisFileFormatField>; depends on T025)
- [X] T027 [P] Create `src/Core.Models/OmnisReport.cs` — `record OmnisReport` with `Name`, `Procedures` (raw source preserved; untranslatable)
- [X] T027b [P] Create `src/Core.Models/OmnisSearchFormat.cs` — `record OmnisSearchRow(string? Field, string Mode, string? Value)` + `record OmnisSearchFormat(string Name, IReadOnlyList<OmnisSearchRow> Rows)` — named record filter; no procedures
- [X] T028 Create `src/Core.Models/OmnisLibrary.cs` — `record OmnisLibrary` with `Name`, `Version`, `Windows`, `Menus`, `FileFormats`, `Reports`, `SearchFormats`, `LibraryVariables` (IReadOnlyList<OmnisVariable> scope=Library; depends on T024, T024c, T026, T027, T027b)

### 2c — Translation Report Types

- [X] T029 [P] Create `src/Core.Models/WarningSeverity.cs` — `enum WarningSeverity { Warning, Error }`
- [X] T030 [P] Create `src/Core.Models/TranslationWarning.cs` — `record TranslationWarning` with `Severity`, `SourcePath`, `OmnisConstruct`, `Message`
- [X] T031 [P] Create `src/Core.Models/TranslationReport.cs` — `record TranslationReport` with `Warnings`, `TotalConstructs`, `UntranslatableCount`; factory method `TranslationReport.Empty`
- [X] T032 [P] Create `src/Core.Models/UnknownConstruct.cs` — `record UnknownConstruct` with `SourcePath`, `OmnisConstruct` text; used as IR node for untranslatable items

### 2d — Core CodeGen Interface (ITargetEmitter)

- [X] T033 Create `src/Core.CodeGen/ITargetEmitter.cs` — platform-neutral interface; methods: `EmitLibraryStart(OmnisLibrary)`, `EmitLibraryEnd()`, `EmitWindow(OmnisWindow)`, `EmitField(OmnisField)`, `EmitProcedure(OmnisProcedure, string ownerName)`, `EmitMenu(OmnisMenu)`, `EmitFileFormat(OmnisFileFormat)`, `EmitSearchFormat(OmnisSearchFormat)`, `EmitReport(OmnisReport)`, `EmitUnknownConstruct(UnknownConstruct)`, `EmitLibraryVariable(OmnisVariable)`, `FinalizeOutput(string outputDirectory)`
- [X] T034 Create `src/Core.CodeGen/TranslationReportBuilder.cs` — mutable builder accumulating `TranslationWarning` entries; `Build() -> TranslationReport`
- [X] T035 Create `src/Core.CodeGen/OmnisLibraryTraversal.cs` — deterministic traversal engine that walks `OmnisLibrary` in defined order (libraryVariables → menus[procedures] → windows[fields → backgroundObjects → procedures] → fileFormats → searchFormats → reports) and dispatches to a registered `ITargetEmitter`; accepts `TranslationReportBuilder`

### 2e — Runtime.Core Types

- [X] T036 [P] Create `src/Runtime.Core/IQueryRunner.cs` — interface with `ExecuteReader`, `ExecuteNonQuery`, `ExecuteScalar<T>` methods accepting SQL string + `IDictionary<string, object?>` parameters
- [X] T037 [P] Create `src/Runtime.Core/RowList.cs` — `RowList` type; `Row` as `IReadOnlyDictionary<string, object?>`; `RowList.Empty` sentinel; `static RowList FromReader(IDataReader reader)` factory
- [X] T038 [P] Create `src/Runtime.Core/LibraryVariableStore.cs` — singleton (`Instance`), `Dictionary<string, object?>` backing, `lock`-protected; `Set`, `Get<T>`, `TryGet<T>` API; `Reset()` for testing
- [X] T038b [P] Create `src/Runtime.Core/FormatVariableStore.cs` — per-form/menu instance (not singleton); same API as `LibraryVariableStore`; owned and cleared by `OmnisFormBase`/`OmnisMenuBase`

**Checkpoint**: `dotnet build OIDLLOTooling.sln` passes. All IR types and interfaces exist. No user-story logic yet.

---

## Phase 3: User Story 1 — Import omnisproj to Omnis Library (Priority: P1) 🎯 First Deliverable

**Goal**: A hand-authored `.omnisproj` JSON file can be read into Omnis Studio as a fully functional Omnis 7 library. This bootstraps the entire system.

**Independent Test**: Hand-author `omnis/export/export-program.omnisproj` (minimal skeleton), import it via the Omnis import program, and verify the resulting Omnis library loads in Omnis Studio without errors.

- [X] T039 [P] [US1] Design the Omnis 7 import program architecture — document the Omnis commands and data structures available for programmatic library construction in `omnis/import/DESIGN.md` (reference `docs/dev/Omnis Programming - Commands/` and `docs/dev/Library Tools/`)
- [X] T040 [US1] Create `omnis/import/import-program.omnisproj` — hand-authored bootstrap `.omnisproj` representing the Omnis import program itself; structure matches schema v1.0; must be a valid, minimal but complete Omnis 7 library
- [X] T041 [US1] Implement JSON parsing in the Omnis import program: read top-level `version`, `name`, `windowFormats`, `menuFormats`, `fileFormats`, `reportFormats`, `searchFormats`, `libraryVariables` fields from the `.omnisproj` file
- [X] T042 [US1] Implement window construction: for each entry in `windowClasses`, create an Omnis window with matching name, title, position, and size
- [X] T043 [US1] Implement field/control construction: for each field in a window's `fields` array, create the corresponding Omnis control using `type` value; log a warning for `Unknown` type values
- [X] T044 [US1] Implement procedure construction: for each procedure in a window's or menu's `procedures` array, create the Omnis procedure using the canonical `number` and `label`; populate its body lines from the `body` string array (includes `Parameter`/`Local variable`/`Format variable` declarations verbatim)
- [X] T044b [US1] Implement format variable construction: for each entry in a window or menu's `formatVariables`, declare the format variable with correct Omnis type
- [X] T045 [US1] Implement library variable construction: for each entry in `libraryVariables`, declare the library variable with the correct Omnis type
- [X] T046 [US1] Implement menu construction: for each entry in `menuFormats`, create the Omnis menu with the given `name` and all procedures (items 1–20 become menu items; blank label = divider)
- [X] T046b [US1] Implement file format construction: for each entry in `fileFormats`, create the Omnis file format object with its typed fields, SQL table name, and memory-only flag
- [X] T046c [US1] Implement report format construction: for each entry in `reportFormats`, create the Omnis report format with preserved procedures (stub; no translation attempted)
- [X] T046d [US1] Implement search format construction: for each entry in `searchFormats`, create the Omnis search format with its ordered rows (field + mode + value)
- [X] T048 [US1] Implement schema version check: read the `version` field at load time; if version is not `"1.0"`, report a descriptive mismatch error and abort without creating a partial library
- [X] T049 [US1] Implement error handling: if JSON is malformed or required fields are missing, report a descriptive error to the user and leave Omnis library state clean (no partial construction)
- [X] T050 [US1] Hand-author `omnis/export/export-program.omnisproj` — skeleton of the export program as a `.omnisproj` file; sufficient windows, methods, and globals to be importable and runnable in Omnis Studio

**Checkpoint**: Import `omnis/export/export-program.omnisproj` via the import program in Omnis Studio. The resulting library appears in the Library Manager and opens without errors.

---

## Phase 4: User Story 2 — Export Omnis Library to JSON (Priority: P2)

**Goal**: A developer runs the Omnis export program on any Omnis 7 library and receives a `.omnisproj` JSON file that faithfully represents the library.

**Independent Test**: Run the export program against a known Omnis 7 library (can use the import program library itself for self-referential test). Inspect the output `.omnisproj` and confirm all windows, methods, and global variables are present and structurally correct per schema v1.0.

- [ ] T051 [P] [US2] Design the Omnis 7 export program architecture — document the Omnis commands for enumerating library objects and reading properties in `omnis/export/DESIGN.md` (reference `docs/dev/Library Tools/` and `docs/ref/Reference/Commands/`)
- [ ] T052 [US2] Implement library enumeration: iterate all window formats, menu formats, file formats, report formats, and library variables in source order
- [ ] T053 [US2] Implement window serialization: for each window, write `name`, `title`, `x`, `y`, `width`, `height`, `modal` fields; serialize `fields` array alphabetically by declaration order
- [ ] T054 [US2] Implement field serialization: for each field, write `number`, `type` (mapped from Omnis internal type to `FieldType` enum string), and optional layout/label/menuName properties; write `rawType` and set `type` to `"Unknown"` for unrecognized field types; emit a warning
- [ ] T054b [US2] Implement background object serialization: for each background object in a window, write `type`, `text?`, and bounds
- [ ] T055 [US2] Implement procedure serialization: for each procedure (in each window, menu, file format, report), write `number`, `label`, and `body` as ordered `string[]` of raw source lines preserving original line content exactly (including `Parameter`/`Local variable`/`Format variable` declaration commands)
- [ ] T055b [US2] Implement format variable serialization: for each window or menu's format variables, write `name` and `omnisType`
- [ ] T056 [US2] Implement library variable serialization: for each library variable, write `name` and `omnisType`
- [ ] T057 [US2] Implement menu serialization: for each menu format, write `name` and `procedures` array sorted by number (items 1–20 are the menu items; blank label = divider)
- [ ] T057b [US2] Implement file format serialization: for each file format, write `name`, `sqlTableName?`, `memoryOnly`, and `fields` array with `name`/`omnisType`/`sqlColumnName?`
- [ ] T057c [US2] Implement search format serialization: for each search format, write `name` and `rows` array with `field?`/`mode`/`value?` for each row in order
- [ ] T059 [US2] Implement deterministic JSON output: alphabetical key ordering, 2-space indent, LF line endings, absent fields omitted rather than null
- [ ] T060 [US2] Implement unsupported construct reporting: accumulate warnings for any object that cannot be serialized; report all warnings after writing the file (do not abort)
- [ ] T061 [US2] Implement file write: prompt for output path; write `<LibraryName>.omnisproj` to the specified location; confirm success to user
- [ ] T062 [US2] Validate output against `contracts/omnisproj-schema-v1.0.json` before confirming success (can use Omnis JSON utilities or write a simple schema check in the export program)

**Checkpoint**: Export the import program library → inspect `.omnisproj` output → re-import it → verify round-trip: the re-imported library opens and its contents match the source. (FR-005 round-trip test.)

---

## Phase 5: User Story 3 — ANTLR4 Grammar for Omnis 7 (Priority: P3)

**Goal**: Every Omnis 7 method body string array from a `.omnisproj` can be parsed into a correct ANTLR4 parse tree. A test suite covers all major language constructs.

**Independent Test**: Run `dotnet test tests/Core.Grammar.Tests/` — 100% pass across all hand-authored test cases covering: assignments, conditionals, loops, procedure calls, SQL commands, window commands, and expression forms.

- [ ] T063 [P] [US3] Research Omnis 7 syntax by reading `docs/dev/Omnis Programming - Commands/`, `docs/ref/Reference/Commands/`, `docs/ref/Reference/Functions/`, and `docs/ref/Reference/Constants/`; document a construct inventory in `src/Core.Grammar/CONSTRUCT-INVENTORY.md`
- [ ] T064 [US3] Create `src/Core.Grammar/Omnis7.g4` — ANTLR4 combined grammar skeleton with file header, section comments, and empty rules for: `program`, `statement`, `expression`, `literal`; confirm ANTLR4 tool can generate C# from it
- [ ] T065 [US3] Implement lexer rules: keywords (`If`, `Else`, `End If`, `For`, `While`, `Loop`, `End Loop`, `Do`, `Quit method`, etc.), identifiers, string literals, numeric literals, operators, and whitespace/comment handling
- [ ] T066 [US3] Implement assignment statement rule: `Set [variable] to [expression]`; cover simple variable assignment and field value assignment forms observed in Omnis 7
- [ ] T067 [US3] Implement conditional rules: `If [condition]` ... `Else` (optional) ... `End If`; handle nested conditionals; produce distinct `ifStatement` tree nodes
- [ ] T068 [US3] Implement loop rules: `For [var] from [expr] to [expr]` ... `End For`; `While [condition]` ... `End While`; `Loop` ... `End Loop`; produce distinct node types per loop form
- [ ] T069 [US3] Implement procedure call rule: `Do [procedure/method name]` with optional `[param list]`; `Do [object].[method]` form
- [ ] T070 [US3] Implement SQL command rules: `Prepare SQL`, `Do SQL`, `Fetch SQL`, `Close SQL`, `Begin Transaction`, `Commit Transaction`, `Rollback Transaction`; produce SQL-specific tree nodes (FR-008)
- [ ] T071 [US3] Implement window command rules: open window, close window, set field value, get field value, bring window to front — referencing `docs/dev/Building Windows/` for exact command forms
- [ ] T072 [US3] Implement expression rules: arithmetic (`+`, `-`, `*`, `/`), string concatenation, logical operators (`And`, `Or`, `Not`), comparison operators, parenthesized expressions, function calls
- [ ] T073 [US3] Wire `DefaultErrorStrategy` and custom `IAntlrErrorListener` in `src/Core.Grammar/OmnisErrorListener.cs`; listener captures `(line, column, message)` tuples; never throws
- [ ] T074 [US3] Create `src/Core.Grammar/OmnisParserFactory.cs` — static factory: `Create(string[] lines) -> (IOmnis7Parser parser, OmnisErrorListener errors)`; joins lines with `\n` and feeds to `CharStreams.fromString()`
- [ ] T075 [US3] Add grammar build target to `Core.Grammar.csproj`: invoke ANTLR4 tool with `-visitor -no-listener` flags to generate C# lexer/parser into `src/Core.Grammar/Generated/`; generated files excluded from manual editing
- [ ] T076 [P] [US3] Write `tests/Core.Grammar.Tests/AssignmentTests.cs` — `[DataTestMethod]`/`[DataRow]` test class; cases: simple assignment, field assignment, chained assignment
- [ ] T077 [P] [US3] Write `tests/Core.Grammar.Tests/ConditionalTests.cs` — cases: simple if, if/else, nested if, empty body if
- [ ] T078 [P] [US3] Write `tests/Core.Grammar.Tests/LoopTests.cs` — cases: For loop, While loop, Loop/End Loop, nested loops
- [ ] T079 [P] [US3] Write `tests/Core.Grammar.Tests/SqlCommandTests.cs` — cases: Prepare SQL, Do SQL, Fetch SQL, full SQL transaction block
- [ ] T080 [P] [US3] Write `tests/Core.Grammar.Tests/WindowCommandTests.cs` — cases: open window, close window, set field value, get field value
- [ ] T081 [P] [US3] Write `tests/Core.Grammar.Tests/ExpressionTests.cs` — cases: arithmetic, string concat, logical, function call, parenthesized
- [ ] T082 [P] [US3] Write `tests/Core.Grammar.Tests/ErrorRecoveryTests.cs` — cases: invalid syntax produces error node, parse continues, error location reported with correct 1-based line index
- [ ] T083 [US3] Verify all grammar tests pass: `dotnet test tests/Core.Grammar.Tests/` — 100% pass rate required before Phase 6 begins (SC-003)

**Checkpoint**: 100% grammar test pass rate. `OmnisParserFactory.Create()` produces a valid parse tree for every test method body.

---

## Phase 6: User Story 4 — Core Code Generation Framework (Priority: P4)

**Goal**: The traversal engine walks any `OmnisLibrary` IR, dispatches to a registered `ITargetEmitter`, records translation warnings, and produces a `TranslationReport` — with no target-platform knowledge in the framework itself.

**Independent Test**: Register a `NullEmitter` (no-op `ITargetEmitter` implementation) and run the traversal against a representative `OmnisLibrary` fixture. Assert: every construct dispatched, `TranslationReport` populated, no exception thrown.

- [ ] T084 [US4] Implement `Core.Parser/OmnisProjLoader.cs` — loads a `.omnisproj` JSON file into `OmnisLibrary` IR using `System.Text.Json`; validates against schema before deserializing; returns deserialized `OmnisLibrary` or throws with descriptive message
- [ ] T085 [US4] Implement `Core.Parser/MethodBodyParser.cs` — for each `OmnisMethod` in the loaded `OmnisLibrary`, invoke `OmnisParserFactory.Create(method.SourceLines)`, attach `ParseTree` and `ParseErrors` to the method; collect all parse errors into `TranslationReport`
- [ ] T086 [US4] Implement `Core.Parser/OmnisIrBuilder.cs` — orchestrates `OmnisProjLoader` → `MethodBodyParser` → returns fully attached `OmnisLibrary` IR ready for code generation
- [ ] T087 [US4] Implement `Core.CodeGen/OmnisLibraryTraversal.cs` (T035 skeleton → full implementation): walk globals → menus → windows (fields → methods) in deterministic order; for each `UnknownConstruct`, call `emitter.EmitUnknownConstruct()` and record a `TranslationWarning`; never abort on unknown constructs (FR-016)
- [ ] T088 [US4] Create `tests/Core.CodeGen.Tests/NullEmitter.cs` — test-only `ITargetEmitter` that records calls (method name + argument summary) for assertion
- [ ] T089 [US4] Write `tests/Core.CodeGen.Tests/TraversalOrderTests.cs` — assert library variables dispatched first, then menus[procedures], then windows in order (fields → backgroundObjects → procedures), then fileFormats, then searchFormats, then reports
- [ ] T090 [US4] Write `tests/Core.CodeGen.Tests/UnknownConstructTests.cs` — assert that each `UnknownConstruct` in the IR produces exactly one `TranslationWarning` in the report (SC-006)
- [ ] T091 [US4] Write `tests/Core.CodeGen.Tests/MultiEmitterTests.cs` — register two independent `NullEmitter` instances sequentially against the same `OmnisLibrary`; assert both receive identical dispatch sequences (FR-018 / SC-005)
- [ ] T092 [US4] Implement `CLI/Commands/ValidateCommand.cs` — Spectre.Console.Cli `Command<ValidateCommand.Settings>`; runs `OmnisProjLoader` validation; prints schema errors to console
- [ ] T093 [US4] Wire `CLI/Program.cs` — `CommandApp` with `validate` command registered

**Checkpoint**: `dotnet test tests/Core.CodeGen.Tests/` passes. `oidllo validate demo/OmnisDemo/demo.omnisproj` runs without errors.

---

## Phase 7: User Story 5 — WinForms Target and Runtime (Priority: P5)

**Goal**: The WinForms emitter, driven by the core framework, produces a compilable WinForms solution that opens windows, runs business logic, and executes SQL as the original Omnis application did.

**Independent Test**: Run the full pipeline against `demo/OmnisDemo/demo.omnisproj`. The generated solution in `demo/OmnisDemo.Generated/` compiles with `dotnet build` and the application opens its main window.

### Runtime Foundation

- [ ] T094 [US5] Implement `src/Runtime.Core/IWindowManager.cs` — interface: `OpenWindow(string name, IReadOnlyDictionary<string, object?> parameters)`, `CloseWindow(string name)`, `BringToFront(string name)`
- [ ] T095 [US5] Implement `src/Runtime.Core/IMenuManager.cs` — interface: `BuildMenu(string menuName)`, `NavigateTo(string menuPath)`
- [ ] T096 [US5] Implement `src/Runtime.WinForms/WinFormsQueryRunner.cs` — `IQueryRunner` over `IDbConnection`/`IDbCommand`; registered at startup; implements `ExecuteReader` → `RowList`, `ExecuteNonQuery`, `ExecuteScalar<T>`
- [ ] T097 [US5] Implement `src/Runtime.WinForms/OmnisFormBase.cs` — abstract WinForms `Form` subclass; `Dictionary<string, Control>` field registry; `SetFieldValue(string, object?)` and `GetFieldValue(string)` backed by control type dispatch; constructor receives `IReadOnlyDictionary<string, object?> parameters`
- [ ] T098 [US5] Implement `src/Runtime.WinForms/WinFormsWindowManager.cs` — `IWindowManager` implementation; opens/closes named `OmnisFormBase`-derived forms; manages active form references
- [ ] T099 [US5] Implement `src/Runtime.WinForms/WinFormsMenuBuilder.cs` — constructs `MenuStrip` from `OmnisMenu` IR; wires menu item click to method call delegates

### WinForms Emitter

- [ ] T100 [US5] Create `src/Targets.WinForms/WinFormsEmitter.cs` — `ITargetEmitter` skeleton with all interface methods stubbed (no-op bodies); registers with `ITargetEmitter` for solution-level output tracking
- [ ] T101 [US5] Implement `EmitWindow()` in `WinFormsEmitter`: use Roslyn `SyntaxFactory` to generate a C# `Form` class inheriting `OmnisFormBase`; constructor wires parameters; `InitializeComponent()` lays out controls
- [ ] T102 [US5] Implement control mapping in `EmitWindow()`: for each `OmnisField`, emit the corresponding WinForms control (`TextBox` for `EntryField`, `Button` for `PushButton`, etc.) per the `ControlType` enum mapping table; for `Unknown` type, call `EmitUnknownConstruct()`
- [ ] T103 [US5] Implement `EmitMethod()` in `WinFormsEmitter`: walk the ANTLR4 parse tree attached to each `OmnisMethod`; emit C# method body using an `Omnis7Visitor` (visitor class over the grammar's parse tree)
- [ ] T104 [US5] Implement `Omnis7Visitor.cs` — ANTLR4 Visitor in `Targets.WinForms`; translate assignment statements, conditionals, loops to equivalent C#; translate SQL commands to `_queryRunner.ExecuteReader/NonQuery/Scalar` calls; translate window commands to `_windowManager.OpenWindow/CloseWindow`; emit `TranslationStubException` throw for unrecognized nodes
- [ ] T105 [US5] Implement `EmitLibraryVariable()` — emit `LibraryVariableStore.Instance.Get<T>()` / `Set()` call sites; emit static typed accessor properties in a generated `AppGlobals.cs` helper class
- [ ] T106 [US5] Implement `EmitSqlDefinition()` — emit a typed SQL helper class for each `OmnisSqlDefinition`; wraps named SQL with parameter binding via `IQueryRunner`
- [ ] T107 [US5] Implement `FinalizeOutput()` — write all emitted syntax trees to disk as `.cs` files using `NormalizeWhitespace()`; write a `.csproj` referencing `Runtime.WinForms`; write a `Program.cs` bootstrap registering `WinFormsQueryRunner` and opening the initial window
- [ ] T108 [US5] Implement `EmitUnknownConstruct()` — emit a C# statement `throw new TranslationStubException("...")` with an inline `// TODO:` comment identifying the Omnis construct and source path; ensure the enclosing method still compiles
- [ ] T109 [US5] Create `src/Runtime.Core/TranslationStubException.cs` — `Exception` subclass carrying `OmnisConstruct` and `SourcePath`; used by generated stubs at runtime
- [ ] T110 [US5] Implement `CLI/Commands/TranslateCommand.cs` — Spectre.Console.Cli command; accepts `--input`, `--target`, `--output`; orchestrates `OmnisIrBuilder` → `OmnisLibraryTraversal` + `WinFormsEmitter` → prints translation report table with Spectre.Console
- [ ] T111 [US5] Register `translate` command in `CLI/Program.cs`
- [ ] T112 [US5] Write `tests/Targets.WinForms.Tests/WindowEmitterTests.cs` — assert a simple single-window `OmnisLibrary` fixture produces C# output containing `class`, `: OmnisFormBase`, and correct control declarations; use snapshot comparison
- [ ] T113 [US5] Write `tests/Targets.WinForms.Tests/MethodEmitterTests.cs` — assert If/Else, For loop, SQL call, and window open/close patterns emit correct C# equivalents
- [ ] T114 [US5] Write `tests/Targets.WinForms.Tests/UnknownConstructStubTests.cs` — assert `Unknown` control type and unrecognized parse node each produce `TranslationStubException` throw and one `TranslationWarning`; generated file compiles

**Checkpoint**: `dotnet test tests/Targets.WinForms.Tests/` passes. `oidllo translate --input fixtures/simple.omnisproj --target winforms --output /tmp/test-out` produces a compilable WinForms solution.

---

## Phase 8: User Story 6 — Real-World Demo Application (Priority: P6)

**Goal**: A purpose-built demo Omnis 7 application exercises the full pipeline end-to-end and serves as the primary evaluation artifact.

**Independent Test**: A reviewer can export the demo `.omnisproj`, run `oidllo translate`, build and run the output, navigate all windows, and execute all SQL operations without errors.

- [ ] T115 [P] [US6] Design the demo application content: document 5+ windows, 1+ parent-child relationship, 3+ SQL CRUD operations, 1+ multi-level menu, 3+ library variables in `demo/OmnisDemo/DEMO-DESIGN.md` (FR-026)
- [ ] T116 [US6] Hand-author `demo/OmnisDemo/demo.omnisproj` — complete `.omnisproj` representing the designed demo application; validated against schema v1.0 (`oidllo validate demo/OmnisDemo/demo.omnisproj` passes)
- [ ] T117 [US6] Import `demo/OmnisDemo/demo.omnisproj` into Omnis Studio using the import program from Phase 3; verify the resulting Omnis library opens with all intended windows, menus, and methods
- [ ] T118 [US6] Run the Omnis export program (from Phase 4) against the imported demo library; compare the re-exported `.omnisproj` to the hand-authored one; confirm round-trip fidelity (SC-004)
- [ ] T119 [US6] Run `oidllo translate --input demo/OmnisDemo/demo.omnisproj --target winforms --output demo/OmnisDemo.Generated`; assert zero compilation errors in the generated solution (FR-027)
- [ ] T120 [US6] Build and run `demo/OmnisDemo.Generated/OmnisDemo.csproj`; perform functional walkthrough: open each window, execute each SQL query, navigate all menus, confirm all library variables are accessible (SC-007)
- [ ] T121 [US6] Review translation report output for the demo; document any translation warnings in `demo/OmnisDemo/TRANSLATION-REPORT.md`; fix grammar or emitter gaps surfaced by real-world constructs
- [ ] T122 [P] [US6] Implement WPF stub emitter `src/Targets.WpfStub/WpfStubEmitter.cs` — bare `ITargetEmitter` implementation that no-ops all methods and writes a single `WpfStub.txt` to output; registers under `--target wpfstub` in CLI; demonstrates SC-005 (zero framework changes required for a new target)
- [ ] T123 [US6] Register `wpfstub` in `CLI/Commands/TranslateCommand.cs`; run `oidllo translate --input demo/OmnisDemo/demo.omnisproj --target wpfstub --output /tmp/wpfstub`; confirm no changes to `Core.*` or `Runtime.Core` were needed

**Checkpoint**: Full pipeline demonstrated. Reviewer can follow the 7-step quickstart and reach a running WinForms demo application from a cold machine. SC-001 through SC-007 all verifiable.

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Hardening across all stories; ensures production-grade quality before the branch is merged.

- [ ] T124 [P] Update `specs/001-omnis-modernization/quickstart.md` with any changes discovered during implementation (exact commands, caveats, known issues)
- [ ] T125 [P] Add `README.md` at repo root with project overview, prerequisites, and pointer to `quickstart.md`
- [ ] T126 [P] Add `src/Core.Grammar/CONSTRUCT-INVENTORY.md` grammar coverage matrix: each Omnis 7 construct, its grammar rule, its IR node type, and its emitter output form
- [ ] T127 [P] Audit all projects for `additionalProperties: false` compliance — verify schema validation rejects any `.omnisproj` with unknown top-level or leaf fields (round-trip fidelity guard)
- [ ] T128 [P] Add `tests/Core.Parser.Tests/RoundTripTests.cs` — export a hand-authored `OmnisLibrary` to JSON → reload → compare; assert structural equality (SC-004 automated test)
- [ ] T129 [P] Add `tests/Core.Parser.Tests/SchemaValidationTests.cs` — assert `OmnisProjValidator` rejects a corpus of malformed `.omnisproj` fixtures with actionable error messages
- [ ] T130 Verify SC-006: run a `.omnisproj` containing deliberate unknown constructs; assert translation report `UntranslatableCount` equals the number of stubs in generated output (1:1 invariant)
- [ ] T131 [P] Run `dotnet test OIDLLOTooling.sln` — ensure 100% pass rate across all MSTest projects
- [ ] T132 [P] Verify `dotnet build` of generated demo produces zero warnings in addition to zero errors
- [ ] T133 Run `oidllo translate` on a fresh clone with only .NET 10 SDK installed (SC-001: clean machine test); document any missing steps in `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup)
  └── Phase 2 (Foundational) — BLOCKS all story phases
        ├── Phase 3 (US1 — Import)     — no story deps
        ├── Phase 4 (US2 — Export)     — no story deps
        ├── Phase 5 (US3 — Grammar)    — no story deps
        └── Phase 6 (US4 — Core CodeGen) — depends on Phase 5 (grammar must be stable)
              └── Phase 7 (US5 — WinForms) — depends on Phase 6 (ITargetEmitter must exist)
                    └── Phase 8 (US6 — Demo) — depends on Phases 3+4+7 (import, export, WinForms all needed)
                          └── Phase 9 (Polish) — depends on all phases
```

### User Story Dependencies

| Story | Can Start After | Blocks |
|---|---|---|
| US1 — Import | Phase 2 complete | US6 (needs import to bootstrap) |
| US2 — Export | Phase 2 complete | US6 (needs export for round-trip) |
| US3 — Grammar | Phase 2 complete | US4 (grammar must be stable before codegen) |
| US4 — Core CodeGen | Phase 5 (US3) complete | US5 (ITargetEmitter contract needed) |
| US5 — WinForms | Phase 6 (US4) complete | US6 (WinForms emitter needed for demo) |
| US6 — Demo | Phases 3+4+7 (US1+US2+US5) complete | Phase 9 |

### Within Each Phase

- Setup tasks marked [P] run in parallel (different project files)
- Foundational IR types have internal dependencies: `OmnisControlType` and `OmnisBounds` → `OmnisField` + `OmnisMethod` → `OmnisWindow` → `OmnisLibrary`
- Within US5: Runtime foundation (T094–T099) before emitter (T100–T111)
- Grammar tests (T076–T082) can be written in parallel with grammar rules (T065–T073)

---

## Parallel Execution Examples

### Phase 2 Foundational (all can launch together after T018 is complete)

```
T019 OmnisBounds.cs
T020 OmnisVariable.cs
T021b OmnisBackgroundObject.cs
T022 ParseError.cs
T024b OmnisMenuItem.cs
T025 OmnisFileFormatField.cs
T026 OmnisFileFormat.cs
T027 OmnisReport.cs
T029 WarningSeverity.cs / T030 TranslationWarning.cs / T031 TranslationReport.cs / T032 UnknownConstruct.cs
T036 IQueryRunner.cs
T037 RowList.cs
T038 LibraryVariableStore.cs
T038b FormatVariableStore.cs
```

### Phase 5 Grammar (rules + tests in parallel)

```
T065 Lexer rules          ← then →  T076 AssignmentTests.cs [P]
T066 Assignment rules               T077 ConditionalTests.cs [P]
T067 Conditional rules              T078 LoopTests.cs        [P]
T068 Loop rules                     T079 SqlCommandTests.cs  [P]
T069 Procedure call rules           T080 WindowCommandTests  [P]
T070 SQL command rules              T081 ExpressionTests.cs  [P]
T071 Window command rules           T082 ErrorRecoveryTests  [P]
T072 Expression rules
```

### Phase 7 WinForms (runtime and emitter skeleton in parallel)

```
T094 IWindowManager.cs    T100 WinFormsEmitter.cs skeleton
T095 IMenuManager.cs      T112 WindowEmitterTests.cs [P]
T096 WinFormsQueryRunner  T113 MethodEmitterTests.cs [P]
T097 OmnisFormBase.cs     T114 UnknownConstructStub  [P]
T098 WinFormsWindowManager
T099 WinFormsMenuBuilder
```

---

## Implementation Strategy

### MVP First (US1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: US1 — Import
4. **STOP and VALIDATE**: Import `omnis/export/export-program.omnisproj` in Omnis Studio
5. Demonstrate bootstrapping is working before proceeding

### Incremental Delivery

1. **Phase 1+2** → Compilable solution skeleton
2. **Phase 3 (US1)** → Import working → bootstrap possible
3. **Phase 4 (US2)** → Export working → `.omnisproj` files can be generated from real libraries
4. **Phase 5 (US3)** → Grammar stable → method bodies parseable (SC-003 gate)
5. **Phase 6 (US4)** → Core framework working → `ITargetEmitter` contract locked
6. **Phase 7 (US5)** → WinForms emitter → first generated application runs
7. **Phase 8 (US6)** → Full demo → SC-001 through SC-007 all verifiable
8. **Phase 9** → Polish → production-ready

### Parallel Team Strategy

After Phase 2 is complete, three workstreams can proceed simultaneously:
- **Stream A**: US1 (Import) + US2 (Export) — Omnis Studio work
- **Stream B**: US3 (Grammar) → US4 (Core CodeGen) — C# grammar + framework
- **Stream C**: US5 (WinForms Runtime) infrastructure — `Runtime.Core` + `Runtime.WinForms` skeleton

These streams converge in Phase 8 (Demo) which requires all three to be complete.

---

## Task Count Summary

| Phase | Phase Name | Tasks | Story |
|---|---|---|---|
| 1 | Setup | T001–T014 | 14 tasks |
| 2 | Foundational | T015–T038 | 24 tasks |
| 3 | US1 — Import | T039–T050 | 12 tasks |
| 4 | US2 — Export | T051–T062 | 12 tasks |
| 5 | US3 — Grammar | T063–T083 | 21 tasks |
| 6 | US4 — Core CodeGen | T084–T093 | 10 tasks |
| 7 | US5 — WinForms | T094–T114 | 21 tasks |
| 8 | US6 — Demo | T115–T123 | 9 tasks |
| 9 | Polish | T124–T133 | 10 tasks |
| **Total** | | **133 tasks** | |

**Parallelizable tasks**: 58 tasks marked [P]
**Story-labelled tasks**: 99 tasks (US1–US6)

---

## Format Validation

All 133 tasks follow the required format: `- [ ] [ID] [P?] [Story?] Description with file path`

- ✅ Every task has a checkbox `- [ ]`
- ✅ Every task has a sequential ID (T001–T133)
- ✅ All parallelizable tasks are marked `[P]`
- ✅ All user-story tasks are marked `[US1]`–`[US6]`
- ✅ Setup and Foundational tasks have no story label
- ✅ Every task includes a specific file path or verifiable action
