# Set report main file

Specifies the main file for the current report, overriding the main file setting from the Sort fields window or the last `Set main file` command.

**Platform:** All

**Parameters:** File name

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Set report main file {file-name}
```

## Description

This command specifies the main file for the current report. When a report is printed, Omnis uses the main file specified either in the Sort fields window or the file set by the last `Set main file` command. The `Set report main file` command overrides the main file setting by specifying a new main file specifically for the report. The setting remains in force until the next `Set report name` command.

## Printing connected files

When printing connected files, it is essential that the child file is made the main file. Only the main file and its connected parent files are automatically read into the current record buffer.

If no sort fields are specified in the report format, the report generator steps through the records in the order defined by the record sequencing number for the main file. Sort fields let you re-order the report records.

## Example

```omnis
Set report name RORDERS
Set report main file {FORDERS}
Clear sort fields
Set sort field OR_CODE
Prompt for destination
Print report
```

## See also

Print report