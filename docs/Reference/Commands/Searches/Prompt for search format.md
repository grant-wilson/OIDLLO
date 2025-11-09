# Prompt for search format

This command displays a dialog box that enables the user to choose a search format. When more than one library is open, the dialog lists searches visible to the current library (search formats in the current library plus those marked as external in other libraries). The dialog also allows the end-user to modify, create, and delete search formats.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Prompt for search format
```

## Description

If the user selects a search name, Omnis sets the flag. If a search is cleared or the window is closed without selecting a search, the flag is cleared. This enables the report to be printed without a search.

When used in a reversible command block, the original search format is restored when the procedure terminates.

## Examples

```omnis
Prompt for report
Prompt for search format
If flag true
    Print report
End If
```

## See also

- `Prompt for report`