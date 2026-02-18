# Data Model: Omnis 7 Modernization Platform

**Branch**: `001-omnis-modernization` | **Date**: 2026-02-17
**Source**: spec.md Key Entities + clarifications from research.md

---

## Overview

Two distinct data models exist in this system:

1. **`.omnisproj` Persistence Model** — the JSON schema that serializes/deserializes Omnis libraries to/from disk (owns round-trip fidelity).
2. **`Core.Models` Semantic IR** — the in-memory C# object graph consumed by the code generation framework (owns translation correctness).

These are separate by design (Constitution Principle V: Modular Architecture). The persistence model is loaded and converted into the IR; they are not the same types.

---

## Part 1: `.omnisproj` Persistence Model

### Top-Level Document

| Field | Type | Required | Notes |
|---|---|---|---|
| `$schema` | `string` (URI) | Yes | e.g., `https://schemas.oidllo.com/omnisproj/v1.0/schema.json` |
| `version` | `string` | Yes | `"1.0"` — string not number; bump minor for additive changes |
| `name` | `string` | Yes | Library name |
| `omnisVersion` | `string` | No | Source Omnis Studio version, for informational use |
| `windowClasses` | `WindowClass[]` | No | Default `[]` |
| `menuClasses` | `MenuClass[]` | No | Default `[]` |
| `taskClasses` | `TaskClass[]` | No | Default `[]` |
| `remoteFormClasses` | `RemoteFormClass[]` | No | Default `[]` |
| `globalVariables` | `GlobalVariable[]` | No | Default `[]` |
| `sqlDefinitions` | `SqlDefinition[]` | No | Default `[]` |

### WindowClass

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | `string` | Yes | Unique within library |
| `title` | `string` | No | Window title bar text |
| `x`, `y` | `integer` | No | Position in pixels |
| `width`, `height` | `integer` | No | Size in pixels |
| `modal` | `boolean` | No | Default `false` |
| `fields` | `Field[]` | No | Default `[]` — ordered by declaration |
| `methods` | `Method[]` | No | Default `[]` — alphabetical by name |

### Field (Control)

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | `string` | Yes | Unique within window |
| `type` | `$defs/ControlType` | Yes | Fixed enum (see below) |
| `x`, `y` | `integer` | No | |
| `width`, `height` | `integer` | No | |
| `label` | `string` | No | Display label or caption |
| `dataName` | `string` | No | Bound Omnis variable name |
| `rawType` | `string` | No | Present only when `type` is `"Unknown"` — preserves original Omnis type string for round-trip |

### ControlType Enum (`$defs/ControlType`)

Known Omnis 7 control types represented as string enum values:

`EntryField` | `TextArea` | `PushButton` | `CheckBox` | `RadioButton` | `ComboBox` | `DropList` | `ListBox` | `Grid` | `TabControl` | `StaticText` | `Picture` | `PagePanel` | `ScrollBar` | `Unknown`

`Unknown` is used when the source Omnis type string is not in this list; `rawType` field preserves the original string.

### Method

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | `string` | Yes | |
| `parameters` | `Parameter[]` | No | Default `[]` — declaration order |
| `localVariables` | `LocalVariable[]` | No | Default `[]` — declaration order |
| `body` | `string[]` | Yes | Ordered array of raw source line strings; may be `[]` for empty methods |

### Parameter / LocalVariable

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | `string` | Yes | |
| `omnisType` | `string` | Yes | Omnis data type string (e.g., `"Character"`, `"Integer"`, `"Number"`) |
| `defaultValue` | `string` | No | Literal default as string |

### GlobalVariable

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | `string` | Yes | |
| `omnisType` | `string` | Yes | Omnis data type string |
| `defaultValue` | `string` | No | |

### SqlDefinition

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | `string` | Yes | |
| `sql` | `string` | Yes | SQL text (may contain Omnis parameter placeholders) |
| `parameters` | `SqlParameter[]` | No | Default `[]` — parameter index order |

### SqlParameter

| Field | Type | Required | Notes |
|---|---|---|---|
| `index` | `integer` | Yes | 0-based position in SQL text |
| `name` | `string` | Yes | Parameter name for documentation |
| `omnisType` | `string` | No | Omnis data type hint |

### MenuClass

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | `string` | Yes | |
| `items` | `MenuItem[]` | No | Default `[]` — declaration order |

### MenuItem

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | `string` | Yes | |
| `label` | `string` | No | Display label |
| `methodName` | `string` | No | Method called on selection |
| `shortcut` | `string` | No | Keyboard shortcut string |
| `items` | `MenuItem[]` | No | Sub-menu items (recursive); default `[]` |

---

## Part 2: `Core.Models` Semantic IR

The IR is produced by `Core.Parser` from a loaded `.omnisproj` document + attached ANTLR4 parse trees. It is what `ITargetEmitter` implementations consume.

### OmnisLibrary

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `Version` | `string` | Schema version from document |
| `Windows` | `IReadOnlyList<OmnisWindow>` | |
| `Menus` | `IReadOnlyList<OmnisMenu>` | |
| `GlobalVariables` | `IReadOnlyList<OmnisVariable>` | |
| `SqlDefinitions` | `IReadOnlyList<OmnisSqlDefinition>` | |

### OmnisWindow

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `Title` | `string` | |
| `Bounds` | `OmnisBounds` | x, y, width, height |
| `IsModal` | `bool` | |
| `Fields` | `IReadOnlyList<OmnisField>` | |
| `Methods` | `IReadOnlyList<OmnisMethod>` | |

### OmnisField

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `ControlType` | `OmnisControlType` (enum) | Maps directly from `ControlType` enum |
| `RawType` | `string?` | Non-null when `ControlType == Unknown` |
| `Bounds` | `OmnisBounds` | |
| `Label` | `string?` | |
| `DataName` | `string?` | |

### OmnisMethod

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `Parameters` | `IReadOnlyList<OmnisVariable>` | |
| `LocalVariables` | `IReadOnlyList<OmnisVariable>` | |
| `SourceLines` | `IReadOnlyList<string>` | Raw lines from `.omnisproj` body array |
| `ParseTree` | `IParseTree?` | ANTLR4 parse tree; null if parse failed |
| `ParseErrors` | `IReadOnlyList<ParseError>` | Errors from grammar (line, column, message) |

### OmnisVariable

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `OmnisType` | `string` | Raw Omnis type string |
| `DefaultValue` | `string?` | |
| `Scope` | `VariableScope` | `Global`, `Instance`, `Local`, `Parameter` |

### OmnisSqlDefinition

| Property | Type | Notes |
|---|---|---|
| `Name` | `string` | |
| `Sql` | `string` | |
| `Parameters` | `IReadOnlyList<SqlParameter>` | |

### TranslationReport

| Property | Type | Notes |
|---|---|---|
| `Warnings` | `IReadOnlyList<TranslationWarning>` | |
| `TotalConstructs` | `int` | |
| `UntranslatableCount` | `int` | |

### TranslationWarning

| Property | Type | Notes |
|---|---|---|
| `Severity` | `WarningSeverity` | `Warning` or `Error` |
| `SourcePath` | `string` | e.g., `Windows[MainWindow].Methods[btnSave_Click].Line[42]` |
| `OmnisConstruct` | `string` | Original Omnis construct text |
| `Message` | `string` | Human-readable description |

### UnknownConstruct (IR node)

Emitted into the IR when a parsed construct has no mapping. Carries `SourcePath` and `OmnisConstruct` text. The emitter converts this to a `TranslationStubException`-throwing stub + a `TranslationWarning` entry.

---

## Part 3: Runtime Data Types (`Runtime.Core`)

### GlobalVariableStore

- Singleton (`GlobalVariableStore.Instance`)
- Backing: `Dictionary<string, object?>` protected by `lock`
- API: `Set(string name, object? value)`, `Get<T>(string name)`, `TryGet<T>(string name, out T? value)`
- Lifecycle: cleared on application startup; persists for process lifetime

### RowList

- Type: `IReadOnlyList<RowList.Row>`
- `Row` type: `IReadOnlyDictionary<string, object?>` (column name → value)
- Eagerly materialized from `IDataReader` by `IQueryRunner`
- `RowList.Empty` static sentinel for queries returning no rows

### IQueryRunner

```
ExecuteReader(string sql, IDictionary<string, object?> parameters) -> RowList
ExecuteNonQuery(string sql, IDictionary<string, object?> parameters) -> int (rows affected)
ExecuteScalar<T>(string sql, IDictionary<string, object?> parameters) -> T?
```

Implemented by `WinFormsQueryRunner` in `Runtime.WinForms` using `IDbConnection`/`IDbCommand` from `System.Data`. Registered at application startup by generated bootstrap code.

---

## Entity Relationships

```
OmnisLibrary
  ├── OmnisWindow[]
  │     ├── OmnisField[]          (has ControlType enum)
  │     └── OmnisMethod[]
  │           ├── OmnisVariable[] (parameters)
  │           ├── OmnisVariable[] (locals)
  │           ├── SourceLines[]   (raw text)
  │           └── ParseTree       (ANTLR4, nullable)
  ├── OmnisMenu[]
  │     └── OmnisMenuItem[]       (recursive tree)
  ├── OmnisVariable[]             (globals, Scope=Global)
  └── OmnisSqlDefinition[]
        └── SqlParameter[]

TranslationReport
  └── TranslationWarning[]        (1:1 with UnknownConstruct IR nodes)

Runtime.Core
  ├── GlobalVariableStore         (singleton)
  ├── RowList                     (value type, per-query)
  └── IQueryRunner                (interface, 1 impl per adapter)
```
