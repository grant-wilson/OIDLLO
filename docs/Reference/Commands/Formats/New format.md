# New format

Creates a new format with the specified type and name.

**Platform:** All

**Parameters:**
- **Format type**: The type of format to create (File, Window, Report, Menu, or Search)
- **New Format name**: The name for the new format

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
New format {format-type/new-format-name}
```

Where `format-type` is one of the following:
- File
- Window
- Report
- Menu
- Search

## Description

This command creates a new format with the specified type and name. `New format` can be used to allow end-users to create new search and report formats, and is used in association with the `Modify format` command. The Design menu does not have to be installed in order to create the new format. 

Attempting to create a format with the same name as one which already exists clears the flag and displays an error message.

## Examples

```omnis
New format {Window/W_My}
Modify format {W_My}
```