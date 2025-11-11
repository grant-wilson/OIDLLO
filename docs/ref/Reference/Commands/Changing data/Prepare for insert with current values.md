# Prepare for insert with current values

This command prepares Omnis for inserting new data into the main file using the values in the current record buffer as a starting point.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Prepare for insert with current values
```

## Description

The `Prepare for insert with current values` command differs from a `Prepare for insert` command in that the fields in the main file are not cleared. Instead, the current record buffer values are retained as a starting point for the new record.

In multi-user mode, the `Prepare for...` commands reread the current records from the data file if another user has edited a record. See `Prepare for edit` for multi-user considerations.

## Examples

```omnis
Set main file {ORDERS}
Prepare for insert with current values
If flag false
    Quit procedure (flag clear)
End If
Enter data
Update files if flag set
```

## See also

- Prepare for insert
- Prepare for edit
- Do not wait for semaphores
- Enter data
- Update files