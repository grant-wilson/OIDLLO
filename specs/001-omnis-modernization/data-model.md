# Data Model: Omnis 7 Modernization Platform

**Branch**: `001-omnis-modernization` | **Date**: 2026-02-17 (revised)
**Source**: Omnis 7 Developer's Guide + Reference (`docs/`), spec.md clarifications

---

## Overview

Two distinct data models exist in this system:

1. **`.omnisproj` Persistence Model** — the JSON schema that serializes/deserializes Omnis 7 libraries to/from disk.
2. **`Core.Models` Semantic IR** — the in-memory C# object graph consumed by the code generation framework.

These are separate by design (Constitution Principle V: Modular Architecture). The persistence model is loaded and mapped into the IR; they are not the same types.

---

## Omnis 7 Object Model: Key Facts from Documentation

Before describing the data structures, these are the essential facts from the Omnis 7 docs that the data model is based on:

### Variable Scopes

Omnis 7 has exactly four developer-accessible variable scopes:

| Scope | Command | Lifetime | Visibility |
|---|---|---|---|
| **Library variable** | `Library variable VAR (Type)` | Library open → close | All procedures in the library |
| **Format variable** | `Format variable VAR (Type)` | First reference → `Clear format variables` or library close | All procedures in the owning window or menu |
| **Local variable** | `Local variable VAR (Type)` | Procedure invocation → return | The declaring procedure only |
| **Parameter** | `Parameter VAR (Type)` | Procedure invocation → return | The declaring procedure only |

> "Global variable" is **not** an Omnis 7 term. Library variables are what other languages call globals. Format variables are what other languages call instance variables (one set per window/menu format).

All four kinds are declared as **commands in the procedure body** — they are the first lines of the source. The `body` array in the schema includes them verbatim.

### Format Objects and Procedure Numbering

Omnis 7 has two kinds of format objects that contain procedures: **window formats** and **menu formats**. A third kind, **report formats**, also has procedures but is treated as untranslatable.

- Each format object has up to **501 numbered procedures** (0–500).
- Procedures are identified **by number** within a format. The label is the programmer-assigned name.
- **Procedure 0** is always the initialization procedure (runs on window open / menu install).
- In **menus**: procedures 1–20 are the menu items (label = item text; empty label = dividing line; two consecutive empty labels end the item list). Procedures 21+ are general subprocedures called with `Call procedure`.
- In **windows**: procedures 1–500 are field procedures and named subroutines.

### Window Fields

Omnis 7 window field types (from `Types of Window Fields.md`):

**Data fields**: `Entry`, `Display`, `Check box`, `Radio button`, `Pushbutton`, `Button area`, `List`, `Picture`, `Popup menu`, `Dropdown list`, `Popup list`, `Combo Box`, `Table`, `External area`

**Background objects** (non-interactive): `Text`, `Rectangle`, `Rounded rectangle`, `Circle`, `Line`

Fields are numbered 1–500 and the number determines field order and tab order.

### File Formats (Data Dictionary)

File format objects define typed field structures mapped to SQL tables (or Omnis data files). They are a first-class library object separate from window formats. File format fields have Omnis 7 data types: `Character [N]`, `Number N dp`, `Short integer`, `Long integer`, `Boolean`, `Date [format]`, `Short date [range]`, `Time`, `Date time`, `Picture`, `Binary`, `Sequence`, `List`, `Field name`.

### SQL

There are **no standalone named SQL objects** stored at library level in Omnis 7. All SQL is embedded in procedure code using commands like `Perform SQL {SELECT ...}`, `Prepare SQL`, `Do SQL`, `Fetch next row`, etc. The file format object is the data dictionary — it defines what fields the SQL results map to.

### Menus: No Nested Item Tree

Menus are **not** a recursive nested tree of items. They are a flat list of up to 20 procedure labels (items) numbered 1–20. Hierarchical menus are created at runtime by calling `Install hierarchical menu` from a menu item procedure. Popup menus are installed using the `Popup menu` window field type.

---

## Part 1: `.omnisproj` Persistence Model

The authoritative definition is `contracts/omnisproj-schema-v1.0.json`. The table below summarizes the key entities.

### Top-Level Document

| Field | Type | Notes |
|---|---|---|
| `$schema` | `string` | Schema URI |
| `version` | `string` | `"1.0"` |
| `name` | `string` | Library name |
| `omnisVersion` | `string` | Export host version (informational) |
| `libraryVariables` | `VariableDecl[]` | Library-scope variables |
| `windowFormats` | `WindowFormat[]` | Window format objects |
| `menuFormats` | `MenuFormat[]` | Menu format objects |
| `fileFormats` | `FileFormat[]` | File format objects (data dictionary) |
| `reportFormats` | `ReportFormat[]` | Report format stubs |

### VariableDecl

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | Variable name (no sigil) |
| `omnisType` | `string` | Full Omnis 7 type string, e.g. `"Character 20"`, `"Number 2 dp"`, `"Short integer"` |
| `initialValue` | `string?` | Raw initial value expression string |

### Procedure

| Field | Type | Notes |
|---|---|---|
| `number` | `integer` (0–500) | **Canonical** identifier within the format |
| `label` | `string` | Procedure label. In menus: item text (empty = divider). In windows: programmer name. |
| `body` | `string[]` | Raw source lines. Includes `Parameter`, `Local variable`, `Format variable` commands verbatim as first lines. |

### WindowFormat

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | Unique within library |
| `title` | `string?` | Title bar text |
| `x`, `y`, `width`, `height` | `integer?` | Position/size in pixels |
| `modal` | `boolean` | Default `false` |
| `palette` | `boolean` | Default `false` |
| `formatVariables` | `VariableDecl[]` | Format-scoped (instance) variables for this window |
| `fields` | `Field[]` | Data fields sorted by field number |
| `backgroundObjects` | `BackgroundObject[]` | Non-interactive shapes/labels |
| `procedures` | `Procedure[]` | Sorted by number. 0 = init. |

### Field

| Field | Type | Notes |
|---|---|---|
| `number` | `integer` (1–500) | Field order / tab order |
| `name` | `string?` | Often the bound file format field name |
| `type` | `FieldType` enum | See enum below |
| `rawType` | `string?` | Present only when `type == "Unknown"` |
| `x`, `y`, `width`, `height` | `integer?` | |
| `label` | `string?` | Button caption or adjacent label |
| `menuName` | `string?` | For `Popup menu` fields: bound menu format name |

**FieldType enum**: `Entry` | `Display` | `Check box` | `Radio button` | `Pushbutton` | `Button area` | `List` | `Picture` | `Popup menu` | `Dropdown list` | `Popup list` | `Combo Box` | `Table` | `External area` | `Unknown`

### BackgroundObject

| Field | Type | Notes |
|---|---|---|
| `type` | `BackgroundObjectType` enum | `Text` | `Rectangle` | `Rounded rectangle` | `Circle` | `Line` | `Unknown` |
| `text` | `string?` | Label text (Text objects only) |
| `x`, `y`, `width`, `height` | `integer?` | |

### MenuFormat

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | `"STARTUP"` has special semantics |
| `formatVariables` | `VariableDecl[]` | Format-scoped variables |
| `procedures` | `Procedure[]` | Sorted by number. 0 = title/init; 1–20 = items; 21+ = subprocedures |

### FileFormat

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | |
| `sqlTableName` | `string?` | Absent = memory-only |
| `memoryOnly` | `boolean` | Default `false` |
| `fields` | `FileFormatField[]` | |

### FileFormatField

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | Field name = default SQL column name |
| `omnisType` | `string` | Omnis 7 data type string |
| `sqlColumnName` | `string?` | Override if different from `name` |

### ReportFormat (stub)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | |
| `procedures` | `Procedure[]` | Raw source preserved for round-trip |

### SearchFormat

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | |
| `rows` | `SearchRow[]` | Ordered; row order is significant |

### SearchRow

| Field | Type | Notes |
|---|---|---|
| `field` | `string?` | File format field name being tested. Absent for `CAL`, `AND`, `OR` rows |
| `mode` | `string` | Comparison operator or row type: `=`, `<>`, `<`, `>`, `<=`, `>=`, `Begins`, `Contains`, `CAL`, `AND`, `OR` |
| `value` | `string?` | Literal comparison value, or expression for `CAL` rows (`[FIELD]` syntax for evaluated expressions). Absent for `AND`/`OR` connector rows |

---

## Part 2: `Core.Models` Semantic IR

The IR is produced by `Core.Parser` from a loaded `.omnisproj` document + attached ANTLR4 parse trees. It is what `ITargetEmitter` implementations consume.

### OmnisLibrary

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `Version` | `string` | Schema version |
| `Windows` | `IReadOnlyList<OmnisWindow>` | |
| `Menus` | `IReadOnlyList<OmnisMenu>` | |
| `FileFormats` | `IReadOnlyList<OmnisFileFormat>` | Data dictionary |
| `Reports` | `IReadOnlyList<OmnisReport>` | Stubs |
| `SearchFormats` | `IReadOnlyList<OmnisSearchFormat>` | Named record filters; used via `Set search name` in procedure code |
| `LibraryVariables` | `IReadOnlyList<OmnisVariable>` | Library-scope variables |

### OmnisWindow

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `Title` | `string` | |
| `Bounds` | `OmnisBounds` | x, y, width, height |
| `IsModal` | `bool` | |
| `IsPalette` | `bool` | |
| `FormatVariables` | `IReadOnlyList<OmnisVariable>` | Scope: `VariableScope.Format` |
| `Fields` | `IReadOnlyList<OmnisField>` | Sorted by field number |
| `BackgroundObjects` | `IReadOnlyList<OmnisBackgroundObject>` | |
| `Procedures` | `IReadOnlyList<OmnisProcedure>` | Sorted by number |

### OmnisField

| Property | Type | Notes |
|---|---|---|
| `Number` | `int` | Field number (1–500) |
| `Name` | `string?` | |
| `FieldType` | `OmnisFieldType` (enum) | 14 known values + `Unknown` |
| `RawType` | `string?` | Non-null when `FieldType == Unknown` |
| `Bounds` | `OmnisBounds` | |
| `Label` | `string?` | |
| `MenuName` | `string?` | For `PopupMenu` fields |

**OmnisFieldType enum**: `Entry`, `Display`, `CheckBox`, `RadioButton`, `Pushbutton`, `ButtonArea`, `List`, `Picture`, `PopupMenu`, `DropdownList`, `PopupList`, `ComboBox`, `Table`, `ExternalArea`, `Unknown`

### OmnisProcedure

| Property | Type | Notes |
|---|---|---|
| `Number` | `int` | 0–500; canonical identity |
| `Label` | `string` | |
| `SourceLines` | `IReadOnlyList<string>` | Raw body lines (includes decl commands) |
| `ParseTree` | `IParseTree?` | ANTLR4 parse tree; null if parse failed |
| `ParseErrors` | `IReadOnlyList<ParseError>` | line, column, message |

### OmnisMenu

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `IsStartup` | `bool` | True if `Name == "STARTUP"` |
| `FormatVariables` | `IReadOnlyList<OmnisVariable>` | Scope: `VariableScope.Format` |
| `Procedures` | `IReadOnlyList<OmnisProcedure>` | Sorted by number |
| `MenuItems` | `IReadOnlyList<OmnisMenuItem>` | Derived view: procedures 1–20 where label is non-empty (stops at two consecutive empty labels) |

### OmnisMenuItem (derived from MenuFormat.Procedures[1..20])

| Property | Type | Notes |
|---|---|---|
| `Number` | `int` | 1–20 |
| `Label` | `string` | Item text as shown on menu |
| `IsDivider` | `bool` | True when label is empty string |
| `Procedure` | `OmnisProcedure` | The procedure body executed when item is selected |

### OmnisVariable

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `OmnisType` | `string` | Raw Omnis 7 type string |
| `DefaultValue` | `string?` | |
| `Scope` | `VariableScope` | `Library`, `Format`, `Local`, `Parameter` |

### OmnisFileFormat

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `SqlTableName` | `string?` | Null = memory-only |
| `IsMemoryOnly` | `bool` | |
| `Fields` | `IReadOnlyList<OmnisFileFormatField>` | |

### OmnisFileFormatField

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `OmnisType` | `string` | |
| `SqlColumnName` | `string` | Defaults to `Name` if not overridden |

### OmnisReport

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `Procedures` | `IReadOnlyList<OmnisProcedure>` | Source preserved; treated as untranslatable |

### OmnisSearchFormat

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `Rows` | `IReadOnlyList<OmnisSearchRow>` | Ordered; row order is significant |

### OmnisSearchRow

| Property | Type | Notes |
|---|---|---|
| `Field` | `string?` | File format field name being tested; null for `CAL`/`AND`/`OR` rows |
| `Mode` | `string` | Comparison operator or row type (`=`, `<>`, `<`, `>`, `<=`, `>=`, `Begins`, `Contains`, `CAL`, `AND`, `OR`) |
| `Value` | `string?` | Literal value or expression string; null for `AND`/`OR` connector rows |

### TranslationReport / TranslationWarning / UnknownConstruct

*(Unchanged from original design)*

| Type | Key Properties |
|---|---|
| `TranslationReport` | `Warnings`, `TotalConstructs`, `UntranslatableCount` |
| `TranslationWarning` | `Severity`, `SourcePath`, `OmnisConstruct`, `Message` |
| `UnknownConstruct` | `SourcePath`, `OmnisConstruct` text |

---

## Part 3: Runtime Data Types (`Runtime.Core`)

*(Unchanged — these are C# runtime types, not Omnis model types)*

### GlobalVariableStore

- Singleton (`GlobalVariableStore.Instance`)  
- Backs **library variables** at runtime (app-lifetime, single instance)
- `Dictionary<string, object?>` protected by `lock`
- API: `Set(name, value)`, `Get<T>(name)`, `TryGet<T>(name, out T? value)`, `Reset()`

### FormatVariableStore

- **New**: per-form instance backing for **format variables**
- One `FormatVariableStore` instance per open window/form
- Same API shape as `GlobalVariableStore` but not singleton
- Owned by `OmnisFormBase` and `OmnisMenuBase`

### RowList

- `IReadOnlyList<Row>` where `Row = IReadOnlyDictionary<string, object?>`
- Eagerly materialized from `IDataReader`
- `RowList.Empty` static sentinel

### IQueryRunner

```
ExecuteReader(string sql, IDictionary<string, object?> parameters) -> RowList
ExecuteNonQuery(string sql, IDictionary<string, object?> parameters) -> int
ExecuteScalar<T>(string sql, IDictionary<string, object?> parameters) -> T?
```

---

## Entity Relationships

```
OmnisLibrary
  ├── LibraryVariables[]         (Scope=Library; app-lifetime "globals")
  ├── OmnisWindow[]
  │     ├── FormatVariables[]    (Scope=Format; window instance vars)
  │     ├── OmnisField[]         (number 1-500; OmnisFieldType enum)
  │     ├── OmnisBackgroundObject[]
  │     └── OmnisProcedure[]     (number 0-500; 0=init)
  │           ├── SourceLines[]  (raw text; includes decl commands)
  │           └── ParseTree      (ANTLR4, nullable)
  ├── OmnisMenu[]
  │     ├── FormatVariables[]    (Scope=Format)
  │     ├── OmnisProcedure[]     (0=title/init; 1-20=items; 21+=subprocs)
  │     └── OmnisMenuItem[]      (derived view of procedures 1-20)
  ├── OmnisFileFormat[]
  │     └── OmnisFileFormatField[]
  ├── OmnisReport[]              (untranslatable stubs)
  │     └── OmnisProcedure[]
  └── OmnisSearchFormat[]        (named record filters; serialized as rows)
        └── OmnisSearchRow[]     (field + mode + value; row order significant)

TranslationReport
  └── TranslationWarning[]       (1:1 with UnknownConstruct IR nodes)

Runtime.Core
  ├── GlobalVariableStore        (singleton; backs library variables)
  ├── FormatVariableStore        (per-window/menu; backs format variables)
  ├── RowList                    (value type, per-query result)
  └── IQueryRunner               (interface; 1 impl per target adapter)
```
