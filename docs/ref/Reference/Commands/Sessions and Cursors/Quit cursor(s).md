# Quit cursor(s)

Disposes of the specified cursor and frees all memory it occupied. This command can quit the current cursor, all cursors in a session, or all cursors across all sessions.

**Platform:** All

**Parameters:** Current, Session, or All option (Current is the default)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Quit cursor(s) (Current|Session|All)
```

## Description

This command has three possible values: Current, Session, or All.

The **Current** option quits the current cursor. If the current cursor is the only remaining cursor, a logoff is carried out and communication with the remote database is disconnected. All memory used by the cursor is released. New `Set current session` or `Set current cursor` commands followed by `Start session` and then `Logon to host` would then be required to recreate the cursor.

This command will close any open import file and will close the SQL driver. If you have used the automatic logon process, closing the driver will log off from the remote computer and disconnect the modem. Otherwise, it will leave you connected and logged on. After a `Quit cursor(s)` command is executed, no other SQL transactions can be performed until another `Start session` command is issued.

The **Session** option performs a quit for all cursors in the session containing the current cursor. A logoff and disconnect from the remote database used by that cursor will be carried out.

The **All** option performs a quit for all cursors. A logoff and disconnect from all the remote databases in use will be carried out.

## Examples

```omnis
; select a cursor and close it
Set current cursor {SQL_1}
Quit cursor(s) (Current)
; or use
Close cursor {SQL_1}
```