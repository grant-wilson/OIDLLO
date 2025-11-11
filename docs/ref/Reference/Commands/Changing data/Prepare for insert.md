# Prepare for insert

This command prepares Omnis for inserting new data into the main file. It clears the main file and prepares to insert a new record into the main file.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Prepare for insert
```

## Description

`Prepare for insert` clears the main file and prepares to insert a new record into the main file. All read/write non-main file records in the current record buffer are reread if a record has been changed. Data in all the read/write files in the buffer, other than the main file, can be edited.

`Prepare for insert` is not the same as the Insert option on the Commands menu, which is equivalent to:

```omnis
Prepare for insert
Enter data
If flag true
   Update files
Else
   Clear main & connected
   Redraw windows
End If
```

The `Enter data` command is required only if the user is to enter data via a window. Data is not written to the disk until the `Update files` command is executed.

Prepare for edit/insert mode is cleared only by `Cancel prepare for update`, `Update files`, or a `Quit all procedures` command. You can build lists, print reports, and change the main file in the middle of an insert without canceling the Prepare for... mode.

If the main file is changed while in `Prepare for insert` mode, the main file at the time of the `Prepare for insert` is used when the `Update files` command is encountered.

In multi-user mode, the Prepare for... commands reread the current records from the data file if another user has edited a record. See `Prepare for edit` for multi-user considerations.

## See also

- Prepare for insert with current values
- Prepare for edit
- Do not wait for semaphores
- Cancel prepare for mode