# Data Model: JSON-Based Omnis Project Format

**Feature Branch**: `001-json-project-format`  
**Model Date**: November 11, 2025  
**Phase**: 1 - Design & Contracts

## Overview

This document defines the data model for the JSON-based Omnis project format. The model represents the structure of Omnis Studio 7 libraries, components, and procedures in a JSON-serializable format optimized for version control and human readability.

## Entity Definitions

### OmnisProject (Root Entity)

Represents the entire Omnis library and serves as the root of the project structure.

**File**: `.omnisproj` (JSON)

**Fields**:
- `schemaVersion` (string, required): Format version identifier (e.g., "1.0.0")
- `projectName` (string, required): Name of the Omnis library
- `omnisVersion` (string, required): Target Omnis Studio version (e.g., "7.0")
- `metadata` (Metadata, required): Creation and modification information
- `libraryAttributes` (object, required): Library-level writable attributes
  - `$copyright` (string, optional): Copyright information
  - `$author` (string, optional): Library author
  - `$desc` (string, optional): Library description
  - Additional writable library attributes from Omnis
- `components` (ComponentReferences, required): References to all component files organized by type

**Relationships**:
- Has many Windows (via `components.windows[]`)
- Has many Menus (via `components.menus[]`)
- Has many Files/Tables (via `components.tables[]`)
- Has many Reports (via `components.reports[]`)
- Has many Searches (via `components.searches[]`)

**Validation Rules**:
- `schemaVersion` must match supported format versions
- `omnisVersion` must be "7.0" or compatible
- All component file references must be valid relative paths
- All referenced component files must exist and be valid JSON

**State Transitions**: N/A (static configuration)

---

### ComponentReferences

Organizes references to component files by type.

**Fields**:
- `windows` (string[], required): Array of relative paths to window JSON files
- `menus` (string[], required): Array of relative paths to menu JSON files
- `tables` (string[], required): Array of relative paths to table/file JSON files
- `reports` (string[], required): Array of relative paths to report JSON files
- `searches` (string[], required): Array of relative paths to search JSON files

**Validation Rules**:
- All paths must be relative to project root
- Paths must use forward slashes (/)
- Files must exist in file system
- No duplicate paths within a component type

---

### Metadata

Common metadata fields for tracking creation and modification.

**Fields**:
- `createdDate` (string, required): ISO 8601 timestamp of creation
- `modifiedDate` (string, required): ISO 8601 timestamp of last modification
- `author` (string, optional): Creator/last modifier name

**Validation Rules**:
- Dates must be valid ISO 8601 format
- `modifiedDate` must be >= `createdDate`

---

### Component (Abstract Base)

Abstract base entity for all Omnis component types. Not directly instantiated.

**Fields**:
- `schemaVersion` (string, required): Format version identifier
- `componentType` (enum, required): Type of component ("window" | "menu" | "table" | "report" | "search")
- `name` (string, required): Component name (must be valid Omnis identifier)
- `metadata` (Metadata, required): Creation and modification information
- `attributes` (object, required): Component-specific writable attributes
- `procedures` (ProcedureReference[], required): Ordered array of procedure references

**Validation Rules**:
- `name` must be valid Omnis identifier (alphanumeric, starts with letter, max 32 chars)
- `componentType` must match actual component schema
- Procedure names must be unique within component
- Procedure order must be preserved during import

---

### Window (extends Component)

Represents an Omnis window class with UI layout and fields.

**File**: `windows/[WindowName].json`

**Fields** (in addition to Component base):
- `attributes.windowType` (enum, required): Type of window ("client" | "palette" | "modal" | "popup")
- `attributes.width` (integer, required): Window width in pixels
- `attributes.height` (integer, required): Window height in pixels
- `attributes.visible` (boolean, optional): Initial visibility state
- `attributes.resizable` (boolean, optional): Can window be resized
- Additional window attributes from Omnis
- `fields` (WindowField[], required): Array of UI field definitions
- `buttons` (ButtonField[], required): Array of button definitions
- `variables` (InstanceVariable[], optional): Instance variable definitions

**Relationships**:
- Has many WindowFields
- Has many ButtonFields
- Has many ProcedureReferences
- May inherit from parent Window (via `$superclass` attribute)

**Validation Rules**:
- Width and height must be positive integers
- Field positions must be within window bounds
- Field names must be unique within window
- Z-order values must be unique and sequential

---

### WindowField

Represents a UI field on a window.

**Fields**:
- `name` (string, required): Field name
- `fieldType` (enum, required): Type of field ("editfield" | "listbox" | "checkbox" | "radiobutton" | "label" | etc.)
- `layout` (FieldLayout, required): Position and size information
- `dataBinding` (string, optional): Bound variable or expression
- `attributes` (object, required): Field-specific attributes
  - Varies by `fieldType` (text properties, data source, etc.)

**Validation Rules**:
- `name` must be valid Omnis identifier
- Layout coordinates must be within parent window bounds
- `fieldType` must be valid Omnis field type
- Data binding must reference valid variable if specified

---

### FieldLayout

Describes the position, size, and z-order of a UI element.

**Fields**:
- `x` (integer, required): Left position in pixels
- `y` (integer, required): Top position in pixels
- `width` (integer, required): Width in pixels
- `height` (integer, required): Height in pixels
- `zOrder` (integer, required): Stacking order (0 = back, higher = front)

**Validation Rules**:
- All dimensions must be non-negative integers
- Z-order must be unique within parent container

---

### ButtonField

Represents a button on a window (specialized WindowField).

**Fields** (in addition to WindowField):
- `attributes.caption` (string, required): Button text
- `attributes.style` (enum, optional): Button style
- `attributes.defaultButton` (boolean, optional): Is default button
- `attributes.cancelButton` (boolean, optional): Is cancel button

---

### Menu (extends Component)

Represents an Omnis menu object - essentially a container of procedures where procedure labels become menu items.

**File**: `menus/[MenuName].json`

**Fields** (in addition to Component base):
- `attributes.menuType` (enum, optional): Type of menu usage ("main" | "popup" | "utility")
- Additional menu-specific attributes from Omnis

**Relationships**:
- Has many ProcedureReferences (procedures 0-500, where 0-20 correspond to menu items)

**Validation Rules**:
- Procedure 0 label becomes menu title
- Procedures 1-20 labels become menu items (if not blank)
- Single blank procedure label creates dividing line
- Two consecutive blank labels terminate menu item list
- Procedures beyond menu items (21-500) can be general utility procedures

**Menu Item Display**:
- Menu items are derived from procedure labels, not stored separately
- Menu item order follows procedure order (1-20)
- Menu item text comes from procedure label/name
- Blank lines and double-blank lines have special meaning for separators and list termination

---

### File (extends Component)

Represents an Omnis table/file (data structure definition).

**File**: `tables/[FileName].json`

**Fields** (in addition to Component base):
- `attributes.fileType` (enum, required): Type of file ("datafile" | "memory")
- `tableFields` (TableField[], required): Array of field definitions
- `indexes` (IndexDefinition[], optional): Array of index definitions
- `data` (DataFile reference, optional): Optional reference to data export file

**Relationships**:
- Has many TableFields
- Has many IndexDefinitions
- Has many ProcedureReferences

**Validation Rules**:
- At least one field must be defined
- Field names must be unique within table
- Index fields must reference existing table fields

---

### TableField

Represents a field definition in an Omnis table/file.

**Fields**:
- `name` (string, required): Field name
- `dataType` (enum, required): Omnis data type (kCharacter | kNumber | kDate | kBoolean | kInteger | kLongint | kBinary | etc.)
- `constraints` (FieldConstraints, required): Type-specific constraints
- `attributes` (object, optional): Additional field attributes

**Validation Rules**:
- `name` must be valid Omnis identifier
- `dataType` must be valid Omnis data type constant
- Constraints must match data type

---

### FieldConstraints

Type-specific constraints for table fields.

**Fields** (varies by data type):
- For kCharacter:
  - `maxLength` (integer, required): Maximum string length
- For kNumber:
  - `precision` (integer, required): Total digits
  - `scale` (integer, required): Decimal places
- For kBinary:
  - `maxSize` (integer, required): Maximum binary size in bytes
- General:
  - `required` (boolean, optional): Cannot be null
  - `unique` (boolean, optional): Must be unique
  - `defaultValue` (any, optional): Default value

**Validation Rules**:
- Constraints must be appropriate for data type
- `scale` must be <= `precision` for numeric fields
- `defaultValue` must match data type

---

### IndexDefinition

Represents an index on an Omnis table/file.

**Fields**:
- `name` (string, required): Index name
- `fields` (string[], required): Array of field names in index
- `unique` (boolean, optional): Is unique index
- `attributes` (object, optional): Additional index attributes

**Validation Rules**:
- All field names must reference existing table fields
- At least one field must be specified
- Index name must be unique within table

---

### Report (extends Component)

Represents an Omnis report definition.

**File**: `reports/[ReportName].json`

**Fields** (in addition to Component base):
- `attributes.pageSetup` (PageSetup, required): Page layout information
- `sections` (ReportSection[], required): Array of report sections

**Relationships**:
- Has many ReportSections
- Has many ProcedureReferences

**Validation Rules**:
- At least one section must be defined
- Section order must be logical (header before detail before footer)

---

### ReportSection

Represents a section in an Omnis report (header, detail, footer, etc.).

**Fields**:
- `sectionType` (enum, required): Type of section ("reportHeader" | "pageHeader" | "detail" | "pageFooter" | "reportFooter")
- `height` (integer, required): Section height in pixels
- `fields` (ReportField[], required): Fields in this section
- `attributes` (object, optional): Section-specific attributes

**Validation Rules**:
- Height must be positive integer
- Field positions must be within section bounds

---

### Search (extends Component)

Represents an Omnis search format.

**File**: `searches/[SearchName].json`

**Fields** (in addition to Component base):
- `attributes.targetFile` (string, required): Name of file/table to search
- `searchFields` (SearchField[], required): Array of search field definitions

**Relationships**:
- References a File/Table (via `targetFile`)
- Has many SearchFields
- Has many ProcedureReferences

**Validation Rules**:
- `targetFile` must reference an existing table in the project
- At least one search field must be defined

---

### ProcedureReference

Represents a reference to a procedure file from a component.

**Fields**:
- `name` (string, required): Procedure name
- `procedureType` (enum, required): Type of procedure ("method" | "event" | "classmethod")
- `filePath` (string, required): Relative path to procedure code file
- `attributes` (object, optional): Procedure-specific attributes
  - `$order` (integer): Position in component's method list
  - Additional procedure attributes

**Validation Rules**:
- `name` must be valid Omnis identifier
- `filePath` must be relative path to valid `.omh` file
- File must exist and contain valid Omnis code
- `$order` must be unique within component

---

### ProcedureFile

Text file containing Omnis programming language code.

**File**: `[component-type]/procedures/[ComponentName]_[ProcedureName].omh`

**Content**: Plain text Omnis code

**Encoding**: UTF-8 with BOM

**Validation Rules**:
- Must be valid Omnis programming language syntax
- File extension must be `.omh`
- Must be UTF-8 encoded with BOM

---

### ResourceFile

Binary file (image, icon, or other resource) stored in native format.

**File**: `resources/[type]/[filename].[ext]`

**Types**:
- Images: PNG, JPEG, GIF, BMP
- Icons: ICO
- Custom: Various binary formats

**Validation Rules**:
- File must exist and be valid for its type
- Referenced in component JSON via relative path
- Path must use forward slashes

---

### InstanceVariable

Represents an instance variable defined on a window class.

**Fields**:
- `name` (string, required): Variable name
- `dataType` (enum, required): Omnis data type
- `scope` (enum, required): Variable scope ("instance" | "class" | "task")
- `attributes` (object, optional): Additional variable attributes

**Validation Rules**:
- `name` must be valid Omnis identifier
- `dataType` must be valid Omnis data type

---

## Entity Relationships Diagram

```
OmnisProject (root)
├── ComponentReferences
│   ├── windows[] → Window[]
│   ├── menus[] → Menu[]
│   ├── tables[] → File[]
│   ├── reports[] → Report[]
│   └── searches[] → Search[]
│
Window
├── fields[] → WindowField[]
│   └── layout → FieldLayout
├── buttons[] → ButtonField[]
│   └── layout → FieldLayout
├── variables[] → InstanceVariable[]
└── procedures[] → ProcedureReference[] → ProcedureFile

Menu
└── procedures[] → ProcedureReference[] → ProcedureFile
    (Procedure 0 = menu title, 1-20 = menu items, 21-500 = utility procedures)

File
├── tableFields[] → TableField[]
│   └── constraints → FieldConstraints
├── indexes[] → IndexDefinition[]
└── procedures[] → ProcedureReference[] → ProcedureFile

Report
├── sections[] → ReportSection[]
│   └── fields[] → ReportField[]
└── procedures[] → ProcedureReference[] → ProcedureFile

Search
├── searchFields[] → SearchField[]
└── procedures[] → ProcedureReference[] → ProcedureFile
```

## Schema Inheritance Hierarchy

```
Component (abstract base)
├── attributes (common)
├── metadata → Metadata
├── procedures[] → ProcedureReference[]
│
├── Window (extends Component)
│   ├── fields[] → WindowField
│   ├── buttons[] → ButtonField
│   └── variables[] → InstanceVariable
│
├── Menu (extends Component)
│   └── procedures[] → ProcedureReference
│       (0=title, 1-20=menu items, 21-500=utility)
│
├── File (extends Component)
│   ├── tableFields[] → TableField
│   └── indexes[] → IndexDefinition
│
├── Report (extends Component)
│   └── sections[] → ReportSection
│
└── Search (extends Component)
    └── searchFields[] → SearchField
```

## Data Flow

### Export Flow

1. Read Omnis library via `$formats` API
2. For each component type:
   - Enumerate components
   - Extract writable attributes
   - Extract nested objects (fields, buttons, menu items, etc.)
   - Extract procedure code from methods
   - Write component JSON file
   - Write procedure files
3. Build ComponentReferences structure
4. Write root `.omnisproj` file

### Import Flow

1. Read and validate `.omnisproj` against schema
2. Create new Omnis library
3. For each component type (in dependency order):
   - Read component JSON files
   - Validate against schema
   - Create component in library via `$add()`
   - Set attributes via `$assign()`
   - Create nested objects (fields, buttons, etc.)
   - Read procedure files
   - Attach procedures to component
4. Resolve cross-references
5. Save library

## Validation Rules Summary

### Schema-Level Validation
- All required fields present
- Field types match schema definitions
- Enum values are valid
- String formats (dates, paths) are correct
- Array items match expected schema

### Business Logic Validation
- Component names are unique within type
- File paths reference existing files
- Cross-references resolve to valid components
- Omnis identifier naming rules followed
- UI element positions within container bounds
- Index fields reference existing table fields
- Procedure order is preserved

### Round-Trip Validation
- Export → Import produces functionally identical library
- All writable attributes preserved
- All relationships preserved
- All procedure code preserved
- Binary resources preserved

## Next Steps

With data model defined, proceed to:
1. Generate JSON schema contract files
2. Create example JSON files for each component type
3. Generate quickstart guide
4. Update agent context
