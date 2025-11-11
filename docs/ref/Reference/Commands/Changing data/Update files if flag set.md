# Update files if flag set

Updates the current record buffer to disk only when the flag is set to true.

**Platform:** All

**Parameters:**
- `Do not cancel pfu` (optional) - Prevents cancellation of Prepare for Update mode

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Update files if flag set [(Do not cancel pfu)]
```

## Description

This command writes the current values in the current record buffer to disk if the flag is set (true). It provides a conditional version of the `Update files` command.

This command is functionally equivalent to:

```omnis
If flag true
  Update files
End If
```

When this command follows an `Enter data` command, the Prepare for Update mode is canceled by default, and the record is stored to disk if the user clicks OK or presses the Return/Enter key. Use the optional `Do not cancel pfu` parameter to prevent cancellation of Prepare for Update mode.

## See also

- `Update files`