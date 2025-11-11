# Set current cursor

Creates a cursor in the current session with the specified cursor name, or makes an existing cursor the current cursor.

**Platform:** All

**Parameters:** SQL cursor name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Set current cursor [{cursor-name}]
```

## Description

Creates a cursor in the current session with the specified cursor name. If that cursor already exists, it becomes the current cursor. The cursors in the same session are always logged onto the same database. Logging on or logging off any of the cursors in a session always logs on or logs off the other cursors in the same session.

Each cursor maintains its own select table, error status, and so on, but the transactions for all the cursors in the same session are all committed or rolled back at the same time. This means that the `Start session`, `Set hostname`, `Set username`, `Set password`, `Logon to host`, `Logoff from host`, `Commit current session`, `Rollback current session`, and `Autocommit` commands act on all the cursors in the same session as the current cursor. The other SQL commands only act on the current cursor.

If there is no current cursor, then `Set current cursor` and `Set current session` are equivalent.

If the cursor name is left blank or a SQL command is sent before a `Set current session` or `Set current cursor` command is encountered, a default session called `CHANNEL_1` is automatically created and made the current session.

Once a cursor has been created, then either `Set current session` or `Set current cursor` can be used to make it the current cursor, but `Set current cursor` cannot be used to move it into another session.

## Examples

```omnis
Set current session {SESSION_1}
Set current cursor {Cursor_1B}
Logon to host
; Deal with errors here
Perform SQL {Select * from CLIENTS}
Set current session {SESSION_1}
Perform SQL {Select * from ORDERS}
; You now have two select tables available,
; to access CLIENTS:
Set current session {Cursor_1B}
; process CLIENTS
Set current session {SESSION_1}
; Process ORDERS
```