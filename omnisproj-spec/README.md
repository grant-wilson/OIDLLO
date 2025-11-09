# Omnis Project Format Specification

This directory contains JSON Schema definitions for the Omnis programming environment project format (`.omnisproj`).

## Overview

The Omnis project format enables source control friendly representation of Omnis libraries by storing all components as JSON files with well-defined schemas. This format facilitates version control, code review, and collaborative development of Omnis applications.

## File Structure

A typical Omnis project directory structure:

```
myproject/
├── myproject.omnisproj          # Root project file
├── windows/
│   ├── MainWindow.json
│   ├── DataEntry.json
│   └── ...
├── files/
│   ├── Customers.json
│   ├── Orders.json
│   └── ...
├── menus/
│   ├── MainMenu.json
│   └── ...
├── reports/
│   ├── Invoice.json
│   └── ...
├── searches/
│   ├── CustomerSearch.json
│   └── ...
└── formats/
    └── ...
```

## Schema Files

### Root Schema

- **`omnisproj.schema.json`** - The main project file schema that defines:
  - Project metadata (name, version, dates, author)
  - Library preferences (shared mode, locking, etc.)
  - Library variables
  - References to constituent format files (windows, files, menus, reports, searches)

### Format Schemas

Located in the `formats/` directory:

- **`window.schema.json`** - Window format definitions including:
  - Window header (title, position, size, style, scrollbars, etc.)
  - Format variables
  - Procedures (event handlers)
  - Objects (controls, fields)
  - Background objects

- **`file.schema.json`** - File format (data structure) definitions including:
  - File mode (read/write, read-only, memory, closed)
  - Field definitions
  - Index definitions
  - File connections/relationships
  - Procedures

- **`menu.schema.json`** - Menu format definitions including:
  - Menu items and structure
  - Keyboard shortcuts
  - Associated procedures
  - Toolbar/toolgroup controls

- **`report.schema.json`** - Report format definitions including:
  - Page margins and layout
  - Sort fields
  - Label settings
  - Export format options
  - Report objects

- **`search.schema.json`** - Search format (query criteria) definitions including:
  - Search lines (criteria)
  - Logical operators (AND, OR)
  - Comparison operators (equals, contains, begins with, etc.)

### Common/Shared Schemas

Located in the `common/` directory:

- **`format-metadata.schema.json`** - Common metadata for all format objects:
  - Name, description, identifier
  - Format type
  - Creation/modification dates
  - Version information
  - Protected and external flags

- **`variable.schema.json`** - Variable and field definitions:
  - Name, description
  - Data type (character, integer, number, date, boolean, etc.)
  - Subtype (precision for numbers, date format, etc.)
  - Initial values
  - Null handling
  - Index status

- **`procedure.schema.json`** - Procedure definitions:
  - Procedure name
  - Procedure text (Omnis commands)
  - Local variables

- **`window-object.schema.json`** - Window objects (controls):
  - Object type (button, edit field, checkbox, etc.)
  - Position and size
  - Visibility and enabled state
  - Text, data source, events
  - Styling (colors, fonts)

## Data Types

### Omnis Data Types

Variables and fields use the following Omnis data types:

- `kCharacter` - Text/string data
  - Subtypes: `kSimplechar`, `kNatchar`
- `kInteger` - Integer numbers
  - Subtypes: `kLongint`, `kShortint`
- `kNumber` - Floating point or fixed decimal numbers
  - Subtypes: `kFloatdp`, `k0dp` through `k14dp` (decimal places)
- `kDate` - Date and time values
  - Subtypes: `kDate1900`, `kDate1980`, `kDate2000`, `kTime`, `kDatetime`
- `kBoolean` - True/false values
- `kSequence` - Auto-incrementing sequence numbers
- `kPicture` - Image data
- `kList` - List/array data
- `kBinary` - Binary data
- `kItemref` - Object references
- `kFieldname` - Field name references

### Window Object Types

Window objects can be:

- `kPushbutton` - Button control
- `kEditfield` - Text input field
- `kCheckbox` - Checkbox control
- `kRadiobutton` - Radio button control
- `kDroplist` - Dropdown list
- `kPopupmenu` - Popup menu
- `kCombobox` - Combo box
- `kListbox` - List box
- `kPicture` - Picture/image control
- `kText` - Static text label
- `kLine`, `kBox`, `kOval`, `kRoundrect` - Graphic shapes
- `kGroup` - Grouped controls
- `kTable` - Data grid/table
- `kBorder` - Border decoration
- `kTab` - Tab control
- `kSubwindow` - Embedded window

### Window Styles

- `kTitle` - Standard window with title bar
- `kDialog` - Dialog window
- `kSimple` - Simple window
- `kNoframe` - Frameless window
- `kPalette` - Palette window

### Search Line Types

- `kSLgte` - Greater than or equal to
- `kSLlte` - Less than or equal to
- `kSLeq` - Equal to
- `kSLneq` - Not equal to
- `kSLcon` - Contains
- `kSLbeg` - Begins with
- `kSLand` - Logical AND operator
- `kSLor` - Logical OR operator
- `kSLcalc` - Calculation

## Usage

### Creating a New Project

1. Create a root directory for your project
2. Create an `omnisproj` file following the root schema
3. Create subdirectories for different format types (windows, files, menus, etc.)
4. Create JSON files for each format object following the appropriate schema
5. Reference these files in the main `omnisproj` file

### Validating Project Files

Use a JSON Schema validator to validate your project files against these schemas:

```bash
# Example using ajv-cli
ajv validate -s omnisproj.schema.json -d myproject.omnisproj
ajv validate -s formats/window.schema.json -d myproject/windows/MainWindow.json
```

### Importing/Exporting

Tools should be developed to:
- Export existing Omnis libraries (.lbr) to this format
- Import this format into Omnis libraries
- Create new libraries from this format

## Schema Version

Current version: **1.0.0**

## References

- Omnis Studio Documentation
- JSON Schema Specification: http://json-schema.org/

## License

[Specify license here]
