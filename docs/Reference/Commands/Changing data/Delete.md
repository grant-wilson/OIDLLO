# Delete

Deletes the current record in the main file without user confirmation.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Delete
```

This command deletes the current record in the main file without prompting the user to confirm the command, so it should be used with caution. The flag is set if the record is deleted, or cleared if there is no main file record. The flag is also cleared if the `Do not wait for semaphores` option is on and the record is locked.

## Examples

The following example allows records selected by a search format to be deleted:

```omnis
Set main file {f_clients}
Set search name S_no_money
Find first on SURNAME (Use search)
Repeat
    Delete
    Next
Until flag false
```

This example checks the semaphore and indicates to the user if the record is locked:

```omnis
Do not wait for semaphores
Delete
If flag false
    OK message {Record in use and can't be deleted}
End If
```