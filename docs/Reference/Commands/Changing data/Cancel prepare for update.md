# Cancel prepare for update

This command cancels the Prepare for update mode and releases any semaphores which may have been set.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Cancel prepare for update
```

## Description

The `Prepare for edit/insert` command is used to prepare Omnis for editing or insertion of records. It is usually followed by an `Update files` command which is the usual way of terminating the Prepare for... state. The `Cancel prepare for update` command provides a way of terminating the Prepare for... state and must be followed by commands which prevent an `Update files` command from being encountered.

When a `Prepare for...` command is executed in multi-user mode, semaphores are used to implement record locking. `Cancel prepare for update` neutralizes the effect of a `Prepare for...` command and releases all semaphores.

This command can be used within a timer procedure so that a timed record release can be implemented.

## Examples

```omnis
Set timer procedure (600 sec) STARTUP/60 {Timer procedure}
Prepare for edit
Enter data
Update files if flag true
Clear timer procedure
```

```omnis
60. Timer procedure
-------------------
Yes/No message {Time's up, cancel edit?}
If flag true
    Cancel prepare for update
    SNA perform a cancel
End If
```

## See also

`Prepare for edit`, `Prepare for insert`, `Prepare for insert with current values`