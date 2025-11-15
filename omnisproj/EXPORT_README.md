# Omnis Library to JSON Export System

## Overview

This system exports all data from an Omnis library to a JSON file format. The code is organized into multiple procedures to stay within Omnis's ~500 line per procedure limit.

## Architecture

The export system consists of the following procedures:

### Main Procedures

1. **ExportLibraryToJSON** - Main entry point that orchestrates the entire export
2. **ExportLibraryAttributes** - Exports library-level metadata
3. **ExportFileFormats** - Exports all file format definitions
4. **ExportFileFormatDetails** - Exports fields and structure for each file format
5. **ExportWindowFormats** - Exports all window format definitions
6. **ExportWindowFormatDetails** - Exports objects and procedures for each window
7. **ExportMenuFormats** - Exports all menu format definitions
8. **ExportMenuProcedures** - Exports procedures for each menu
9. **ExportReportFormats** - Exports all report format definitions
10. **ExportSearchFormats** - Exports all search format definitions
11. **ExportLibraryVariables** - Exports library variable definitions

### Helper Procedures

12. **JSONEscape** - Escapes special characters in strings for JSON compatibility
13. **BoolToJSON** - Converts Omnis boolean values to JSON true/false

## How to Use

### Setup

1. Copy all procedures from `export_to_json.txt` into your Omnis library
2. Each procedure should be created as a separate menu procedure or window procedure
3. Ensure the FileOps external commands are available in your Omnis installation

### Execution

To export your library to JSON:

```omnis
; Set the output file path
Calculate #1 as 'C:\OutputPath\library_export.json'

; Call the main export procedure
Do procedure ExportLibraryToJSON
```

### Parameters

- **Input Parameter (#1)**: Full file path where the JSON file should be saved
  - Example: `'C:\Exports\MyLibrary.json'`
  - The file will be created if it doesn't exist
  - Existing files will be overwritten

### Output Format

The generated JSON file has the following structure:

```json
{
  "library": "LibraryName",
  "exportDate": "2025-11-12",
  "exportTime": "14:30:00",
  "libraryAttributes": {
    "name": "LibraryName",
    "pathname": "C:\\Path\\To\\Library.lbs",
    "disksize": 1234567,
    "freesize": 123456,
    "shared": false,
    "locked": false,
    "extension": false,
    "userlevel": 0
  },
  "fileFormats": [
    {
      "name": "CUSTOMERS",
      "description": "Customer database",
      "ident": 1,
      "modDate": "2025-11-12",
      "createDate": "2025-01-01",
      "fields": [
        {
          "name": "CUSTID",
          "type": 3,
          "subtype": 1,
          "sublen": 0
        }
      ]
    }
  ],
  "windowFormats": [
    {
      "name": "MainWindow",
      "description": "Main application window",
      "ident": 2,
      "modDate": "2025-11-12",
      "createDate": "2025-01-01",
      "objects": [
        {
          "name": "Field1",
          "ident": 1
        }
      ],
      "procedures": [
        "Initialize",
        "ButtonClick"
      ]
    }
  ],
  "menuFormats": [...],
  "reportFormats": [...],
  "searchFormats": [...],
  "libraryVariables": [...]
}
```

## Data Types Exported

### Library Attributes
- Name, pathname, disk size, free size
- Shared, locked, extension status
- User level

### File Formats
- Name, description, identifier
- Creation and modification dates
- Field definitions (name, type, subtype, length)

### Window Formats
- Name, description, identifier
- Creation and modification dates
- Object list (fields, buttons, etc.)
- Procedure names

### Menu Formats
- Name, description, identifier
- Procedure names

### Report Formats
- Name, description, identifier

### Search Formats
- Name, description, identifier

### Library Variables
- Name, type, subtype

## Limitations

1. **Procedure Text**: Does not export the actual procedure code (due to $proctext restrictions on protected formats)
2. **Binary Data**: Does not export $formatdata (binary representation of formats)
3. **Open Data**: Does not export actual data records from data files (only structure)
4. **Complex Objects**: Simplified export for complex nested objects

## Technical Notes

### String Handling

The `JSONEscape` procedure handles these special characters:
- Double quotes (") → \"
- Backslashes (\) → \\
- Carriage return (ASCII 13) → \n
- Line feed (ASCII 10) → \n
- Tab (ASCII 9) → \t

### Boolean Values

Omnis boolean values (kTrue/kFalse) are converted to JSON standard `true`/`false`

### File Operations

Uses the FileOps external commands:
- `CreateFile` - Creates the output file
- `OpenFile` - Opens file for writing
- `WriteFile` - Writes JSON content
- `CloseFile` - Closes the file

### Memory Considerations

The entire JSON output is built in memory before writing to disk. For very large libraries:
- Consider exporting in chunks
- Write to file incrementally
- Monitor available memory

## Error Handling

The system provides basic error handling:
- File creation errors
- File open errors
- File write errors

Error codes are returned by FileOps commands and displayed in error messages.

## Extending the System

To export additional data:

1. **Add New Export Procedure**: Create a procedure following the pattern of existing export procedures
2. **Call from Main**: Add call to new procedure in `ExportLibraryToJSON`
3. **Format JSON**: Ensure proper JSON formatting with commas and newlines
4. **Use Helpers**: Use `JSONEscape` for string values and `BoolToJSON` for boolean values

### Example Extension

```omnis
; Add to ExportLibraryToJSON after existing exports:
Do procedure ExportCustomData
Calculate lvJSONOutput as con(lvJSONOutput,',',chr(13,10),#S1)
```

## Constants Used

The code uses these Omnis constants:
- `kTrue` - Boolean true value
- `kFalse` - Boolean false value
- Format type constants (kFile, kWindow, kReport, kSearch, kMenu)

## Variables Used

### Local Variables (lv prefix)
- `lvOutputPath` - Output file path
- `lvError` - Error code from file operations
- `lvJSONOutput` - Accumulated JSON string
- `lvLibName` - Library name
- `lvCount` - Item counts
- `lvFirst` - First item flag (for comma handling)

### System Variables
- `#1`, `#S1`, `#S2` - Parameter passing and return values
- `#L1`, `#L2` - Lists for format data
- `#L`, `#LN` - Current line and line count
- `$clib` - Current library reference

## Performance Considerations

1. **Large Libraries**: Export time increases with library size
2. **String Concatenation**: Many string concatenations may impact performance
3. **File I/O**: Writing large files may take time
4. **Memory Usage**: Entire JSON built in memory before writing

## Troubleshooting

### "Error creating file"
- Check file path is valid
- Ensure write permissions on directory
- Verify disk space available

### "Error opening file"
- File may be locked by another process
- Check file path syntax

### "Error writing to file"
- Disk may be full
- File may have become locked during operation

### Export incomplete
- Check for very large string fields
- Verify all procedures are correctly defined
- Check for protected formats that may have limited access

## License and Usage

This code is provided as a reference implementation for exporting Omnis library data to JSON format. Modify as needed for your specific requirements.
