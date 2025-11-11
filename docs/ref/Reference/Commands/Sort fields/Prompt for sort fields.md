# Prompt for sort fields

Opens the Sort fields dialog for a specified report format, allowing users to modify sort fields and main file/list settings.

**Platform:** All

**Parameters:** 
- `report-name` - The name of the report format

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Prompt for sort fields report-name
```

## Description

This command opens the Sort fields dialog for the specified report format. It operates in the same way as the Sort Fields option in the Modify menu of the report designer. It allows the user to modify the sort fields and main file/list setting for the current report.

The flag is set to true if the user confirms the changes, or false if they cancel.

## Examples

```omnis
Yes/no message {Do you want to change the sort fields for [sys(80)]?}
If flag true
    Prompt for sort fields [sys(80)]
End if
Call procedure 44 {Print}
```