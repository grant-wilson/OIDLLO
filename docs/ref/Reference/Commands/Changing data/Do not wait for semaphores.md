# Do not wait for semaphores

This command causes all commands which set semaphores to return with a flag clear if the semaphore is not available.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Do not wait for semaphores
```

## Description

If `Do not wait for semaphores` is run first in a procedure, it will ensure that any subsequent commands that lock records, such as `Prepare for...` and `Update` commands, do not wait for records to be released. It causes the command to return a flag false and control to return immediately to the procedure if a record is locked.

### Semaphores

Semaphores are internal flags or indicators set in the data file to show other users that the record has been required elsewhere for editing. Semaphores are only set when running in multi-user mode, that is, the data file is located on a networked server, a Macintosh volume, or on a DOS machine on which SHARE has been run.

The commands which set semaphores are currently `Prepare for edit`, `Prepare for insert`, `Update files` and `Delete`, and also, if prepare for update mode is on and the file acted upon is Read/Write, `Single file find`, `Load connected records`, `Set read/write files`, all types of `Find`, `Next`, and `Previous`. `Update file` commands lock the whole data file while indexes are re-sorted.

The `Edit/Insert` commands from the Commands menu always wait for a semaphore, as do automatic find entry fields.

## Examples

```omnis
Do not wait for semaphores
Prepare for edit
If flag true
    Set read-only files {FLOOKUP}
    Single file find on LO_CODE (Exact match)
    If flag false
        OK message {Can't find record [LO_CODE]}
        Cancel prepare for update
        Quit procedure (flag clear)
    End If
    Repeat
        Working message (Cancel) {Locking record [LO_CODE]}
        Set read/write files {FLOOKUP}
    Until flag true
    Repeat
        Update files
    Until flag true
End If
```

This procedure illustrates how any command which causes a change in record locking requirements can fail (returning flag false). If, when in Prepare for mode, a `Single file find` cannot lock the new record, it returns a flag false. This could mean either that the record could not be found, or that it was in use by another workstation. For this reason, it was made read-only before the `Single file find` and then changed to read/write. Note also that `Update files` can fail if the file cannot be locked while the indexes are re-sorted:

```omnis
Repeat
    Update files
Until flag true
```

## See also

Wait for semaphores