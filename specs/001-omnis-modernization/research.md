# Research: Omnis 7 Modernization Platform

**Branch**: `001-omnis-modernization` | **Date**: 2026-02-17
**Purpose**: Resolve all NEEDS CLARIFICATION items from Technical Context before Phase 1 design.
**Omnis Language Reference**: `docs/` — official Omnis 7 Developer's Guide and Reference (converted from PDF). This is the authoritative source of truth for all Omnis 7 language constructs, commands, functions, and attributes used in grammar and parser implementation.

---

## 1. ANTLR4 Grammar for Omnis 7

### Decision: Combined grammar, Visitor pattern, DefaultErrorStrategy

| Concern | Decision | Rationale |
|---|---|---|
| Grammar structure | Single combined `grammar Omnis7;` file | Omnis 7 is a uniform line-oriented language — no lexical modes needed. Single file avoids `import` complexity; grammars-v4 handles VBA/COBOL/Pascal at similar scale in single files. |
| Traversal pattern | **Visitor** (not Listener) | Code generation requires returning synthesized values up the tree and controlling traversal order — the canonical Visitor use case. Generate with `-visitor -no-listener`. |
| Error recovery | `DefaultErrorStrategy` (ANTLR4 default) | Performs single-token deletion/insertion, continues parsing, emits `ErrorNode` for recovery points. Always returns a partial tree. Do NOT use `BailErrorStrategy`. |
| Custom error listener | `IAntlrErrorListener` registered after `RemoveErrorListeners()` | Captures structured `(line, column, message)` tuples without disrupting recovery. Never throw from inside the listener. |
| C# NuGet package | `Antlr4.Runtime.Standard 4.13.1` | Official ANTLR package. Use `CharStreams.fromString()` (not deprecated `AntlrInputStream`). |
| Input format | Join line array with `\n`, feed to `CharStreams.fromString()` | ANTLR normalizes line endings; 1-based line numbers from the parser map directly to the source array index. |
| EOF handling | Last statement's trailing newline is optional in grammar | Prevents parse failures when method body lines lack trailing newline on final entry. |
| File organization | Single `.g4` file, sectioned with comments | Sections: (1) program structure, (2) statements/control flow, (3) assignments, (4) SQL commands, (5) window commands, (6) procedure calls, (7) expressions, (8) lexer rules. |
| Test framework | MSTest (`Microsoft.Testing.Platform` + `MSTest.TestFramework`), data-driven `[DataTestMethod]`/`[DataRow]` tests | One test class per construct group. `[TestInitialize]` helper builds lexer/parser. Grammar tests are isolated from visitor/emitter tests. |

### Alternatives Considered
- Separate lexer+parser grammars: rejected — no lexical modes needed, adds build complexity.
- Listener pattern: rejected — requires manual stack management for scoping; Visitor returns values naturally.
- `BailErrorStrategy`: rejected — throws on first error, no partial tree; use only in two-pass fast-fail scenarios.

---

## 2. `.omnisproj` JSON Schema Design

### Decision: Faithful Omnis 7 object model — format objects with numbered procedures, format/library variables, file formats, report stubs

| Concern | Decision | Rationale |
|---|---|---|
| Schema version location | Top-level `$schema` URI + `"version": "1.0"` string field | `$schema` enables auto-discovery; separate `version` string decouples document versioning from URI path. |
| Forward compatibility | Non-`required` new fields with explicit `default` values; `additionalProperties: true` on container objects | Older readers tolerate unknown keys; newer readers apply defaults for missing fields. |
| Breaking changes | Major URI bump (`/v2/`) required; never reuse version string | Enforces clean migration documentation. |
| Top-level object kinds | `windowFormats`, `menuFormats`, `fileFormats`, `reportFormats`, `libraryVariables` | Matches actual Omnis 7 library structure. No `taskClasses`, `remoteFormClasses`, or `sqlDefinitions` — those are not Omnis 7 constructs. |
| Variable scopes | `libraryVariables` at top level; `formatVariables` inside each window/menu; `Local variable`/`Parameter` declarations live verbatim in `Procedure.body` | Three developer-accessible Omnis 7 scopes: Library, Format, Local. Parameters are declared as procedure body commands, not separate metadata. |
| Procedure identity | `number` (0–500, integer, required) + `label` (string, required) | Number is canonical in Omnis 7. Label is programmer-assigned documentation. Empty label in a menu = divider item. |
| Menu item model | Menu items are procedures 1–20 by number; label = item text; empty = divider; two consecutive empties end item list | Omnis menus are flat; there is no nested item array. Hierarchy is created at runtime via `Install hierarchical menu`. |
| Field type enum | `$defs/FieldType` — `Entry`, `Display`, `Check box`, `Radio button`, `Pushbutton`, `Button area`, `List`, `Picture`, `Popup menu`, `Dropdown list`, `Popup list`, `Combo Box`, `Table`, `External area`, `Unknown` | Exact Omnis 7 field type names from the documentation. `Unknown` enables lossless round-trip for forward-compatible types. |
| Background objects | `$defs/BackgroundObjectType` — `Text`, `Rectangle`, `Rounded rectangle`, `Circle`, `Line`, `Unknown` | Non-interactive static decorations inside a window; stored separately from interactive fields. |
| File format object | `fileFormats[]` with `fields[]` (`name`, `omnisType`, `sqlColumnName?`) | File formats are a first-class Omnis 7 library object (the data dictionary). Required for correct SQL codegen. |
| Report format object | `reportFormats[]` stub with `procedures[]` | Reports are first-class library objects but untranslatable; raw source preserved for round-trip. |
| SQL encoding | No library-level SQL objects. All SQL is in `Procedure.body` lines verbatim. | SQL in Omnis 7 is always embedded in procedure code (`Perform SQL`, `Prepare SQL`, etc.). |
| Required vs optional | Minimal `required` set; absent preferred over `null` for optional fields | Cleaner diffs; avoids null-handling branches in readers. |
| Leaf object strictness | `additionalProperties: false` on leaf types | Catches schema drift early. |
| C# validator | `JsonSchema.Net` (`Gregsdennis.JsonSchema.Net`) | Active maintenance, full Draft-07 support. |
| Key ordering | Alphabetical | Diff-stable, tool-independent. |
| Numeric precision | Integer pixels for coordinates | Prevents float drift. |
| Indentation | 2-space indent, LF line endings | Enforced via `.editorconfig`. |

### Alternatives Considered
- Library-level `sqlDefinitions` array: rejected — no such construct exists in Omnis 7; SQL is always in procedure body.
- Named methods (no number): rejected — Omnis 7 procedures are numbered, not named; label is optional documentation.
- Global variables at top level: rejected — "global" is not an Omnis 7 term; correct term is "library variable". Format variables are per-window/menu instance; local variables and parameters are in procedure body.
- taskClasses / remoteFormClasses: rejected — Omnis Studio modern constructs, not present in Omnis 7.
- Nested menu item tree: rejected — Omnis menus show items as procedures 1–20; no recursive nested structure in the format.

---

## 3. C# Code Generation Framework Architecture

### Decision: Two-phase Visitor+Strategy, explicit IR, Roslyn SyntaxFactory, .NET 10, Spectre.Console.Cli

| Concern | Decision | Rationale |
|---|---|---|
| Emitter pattern | Two-phase: ANTLR4 Visitor (ANTLR4 parse tree → IR), then Strategy (`ITargetEmitter` — IR → target code) | Decouples traversal from output; emitters consume clean IR, not raw ANTLR4 nodes; adding a new target is just `ITargetEmitter` implementation. |
| Abstract constructs | Explicit platform-neutral semantic IR (`OmnisWindow`, `OmnisMethod`, `UnknownConstruct`, etc.) | IR is ANTLR4-agnostic, serializable, independently unit-testable. `UnknownConstruct` nodes are the natural source for both the translation report and `NotImplementedException` stubs. |
| WinForms code generation | Roslyn `SyntaxFactory` (`Microsoft.CodeAnalysis.CSharp`) | Guarantees syntactically valid output; `NormalizeWhitespace()` for formatting; industry standard for programmatic C# generation. T4 and StringBuilder rejected for dynamic structures. |
| .NET version | **.NET 10 LTS** (released Nov 2025, supported ~Nov 2028) | Current LTS release; WinForms on .NET 10 is mature; C# 14 features useful for IR model. Fallback: .NET 8 LTS if organizational constraint. |
| CLI framework | **Spectre.Console.Cli** | Rich table/progress output for translation reports; attribute-based command routing; appropriate for a developer-facing tool. `System.CommandLine` is conservative alternative if minimal deps preferred. |

### Project Layout

| Project | Dependencies | Purpose |
|---|---|---|
| `Core.Models` | None | Omnis semantic IR types (`OmnisWindow`, `OmnisMethod`, `OmnisField`, `UnknownConstruct`, etc.) |
| `Core.Grammar` | `Antlr4.Runtime.Standard` | ANTLR4 grammar + generated lexer/parser; referenceable assembly |
| `Core.Parser` | `Core.Models`, `Core.Grammar` | Walks ANTLR4 parse tree → IR; owns `TranslationReport` builder |
| `Core.CodeGen` | `Core.Models` | `ITargetEmitter` interface, emitter registry, traversal engine, `TranslationReport` |
| `Targets.WinForms` | `Core.CodeGen`, `Core.Models`, Roslyn | Implements `ITargetEmitter`; emits C# WinForms solution via `SyntaxFactory` |
| `Runtime.Core` | `System.Data` | `GlobalVariableStore`, `IWindowManager`, `IQueryRunner`, `RowList`, `TranslationStubException` |
| `Runtime.WinForms` | `Runtime.Core`, `System.Windows.Forms` | `OmnisFormBase`, `WinFormsWindowManager`, `WinFormsMenuBuilder`, `WinFormsQueryRunner` |
| `CLI` | `Core.CodeGen`, `Targets.WinForms`, `Core.Parser`, `Spectre.Console.Cli` | `dotnet tool` entry point |
| `Tests.*` | Respective project + MSTest | Grammar, parser, codegen, emitter tests |

### Alternatives Considered
- Visitor-per-target (emitter re-implements traversal): rejected — duplicates traversal logic in every target.
- Pipeline/middleware: rejected — poorly suited to tree-shaped data.
- Direct `ParseTree` → emitter (no IR): rejected — hard-couples every emitter to ANTLR4 grammar.
- T4 templates: rejected — poor maintainability for dynamically-structured output.
- `Cocona` CLI: rejected — convention-magic unsuitable for a non-trivial command surface.

---

## 4. WinForms Runtime Architecture

### Decision: Static singleton global store, constructor parameter injection, dictionary-backed field access, `IQueryRunner` over `System.Data`

| Concern | Decision | Rationale |
|---|---|---|
| Global variable store | Static singleton `LibraryVariableStore` in `Runtime.Core`; `Dictionary<string, object?>` backing; typed helpers (`GetString`, `GetInt`, etc.) | Matches Omnis app-lifetime single-instance semantics exactly; no DI overhead; thread-safety via `lock` sufficient for WinForms single UI thread. |
| Format variable store | Per-window/menu instance `FormatVariableStore`; owned by `OmnisFormBase`/`OmnisMenuBase` | Matches Omnis format variable semantics: one instance per open form, cleared on close. Same API shape as `LibraryVariableStore` but not singleton. |
| Form parameter passing | Constructor injection: `new MyForm(IReadOnlyDictionary<string, object?> parameters)` | Parameters available before any Form logic runs (matches Omnis "pass at open time"); sealed against external mutation; generation-time verifiable. |
| Named field value access | `OmnisFormBase.SetFieldValue(string, object?)` / `GetFieldValue(string)` backed by `Dictionary<string, Control>` | Reflection-free; control resolved by name → property accessed by control type; generated typed accessors as optional syntactic sugar only. |
| Abstract SQL interface | `IQueryRunner` in `Runtime.Core` with `ExecuteReader`, `ExecuteNonQuery`, `ExecuteScalar` methods; `WinFormsQueryRunner` implements via `IDbConnection`/`IDbCommand` | `System.Data` is the universal .NET provider abstraction; `IQueryRunner` narrows the surface to Omnis-relevant operations; mockable in unit tests. |
| Result set (row list) | `RowList` in `Runtime.Core`: eagerly materialized `IReadOnlyList<IReadOnlyDictionary<string, object?>>` | Omnis row lists are fully in-memory; eager materialization closes the `IDataReader` promptly; no WinForms dependency; `foreach` maps directly to Omnis `Loop` constructs. |
| Core/Adapter boundary | Core: interfaces + data types only. Adapter: `System.Windows.Forms` references, `OmnisFormBase`, concrete manager implementations. | Enforces FR-024 (new runtime = implement interface only, no core changes); zero WinForms imports in `Runtime.Core`. |

### Alternatives Considered
- DI container for global store: rejected — Omnis globals have no concept of scope registration.
- Property bag (post-Show property setting): rejected — splits construction from initialization, allows unsynchronized state.
- Runtime reflection for field access: rejected — fragile, unverifiable at generation time.
- Dapper / EF Core: rejected — impose conventions conflicting with Omnis dynamic string-keyed SQL model.
- Lazy `IDataReader` for `RowList`: rejected — requires open connection; conflicts with Omnis "fetch once, act later" semantics.

---

## 5. Summary Decision Index

| Area | Key Decision |
|---|---|
| Source language | Omnis 7 (legacy); language reference: `docs/` |
| Grammar type | Combined ANTLR4 grammar, Visitor pattern |
| Grammar error handling | `DefaultErrorStrategy` + custom `IAntlrErrorListener` |
| ANTLR4 C# package | `Antlr4.Runtime.Standard 4.13.1` |
| Schema structure | Format objects (`windowFormats`, `menuFormats`, `fileFormats`, `reportFormats`); `$defs/FieldType` enum; strict leaf types |
| Schema design | Numbered procedures (0–500) + label; menu items = procs 1–20; format/library variable distinction; no taskClasses/sqlDefinitions |
| Schema validation | `JsonSchema.Net` |
| JSON determinism | Alphabetical keys; ordered arrays; 2-space LF; no floats; absent not null |
| IR layer | Explicit semantic IR in `Core.Models`; `UnknownConstruct` for untranslatables |
| Emitter pattern | `ITargetEmitter` Strategy interface driven by framework traversal |
| WinForms code gen | Roslyn `SyntaxFactory` |
| .NET version | .NET 10 LTS |
| CLI framework | Spectre.Console.Cli |
| Global variables | Static singleton `LibraryVariableStore` in `Runtime.Core`; per-window `FormatVariableStore` for format-scoped vars |
| Form parameters | Constructor injection via `IReadOnlyDictionary<string, object?>` |
| Field access | `OmnisFormBase` dictionary-backed `SetFieldValue`/`GetFieldValue` |
| SQL abstraction | `IQueryRunner` in core wrapping `System.Data` primitives |
| Result sets | Eagerly materialized `RowList` in `Runtime.Core` |
| Untranslatable constructs | `NotImplementedException` stub + translation warning (1:1 per construct) |
