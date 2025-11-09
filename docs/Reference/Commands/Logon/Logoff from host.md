# Logoff from host

Causes a logoff from the current session without disconnecting from the remote database.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Logoff from host
```

## Description

This command causes a logoff from the current session without disconnecting from the remote database. A Commit is carried out on any uncommitted transactions. 

Another `Set hostname`, `Set username`, `Set password`, and `Logon to host` sequence can be used to log the session onto another database, or the same database as another user, for the same remote database. Alternatively, another `Start session` can be issued to disconnect from the current remote database and set up communication with another remote database. 

`Logoff from host` places Omnis in an "Off-line" state. This means that another `Logon to host` must be executed before proceeding with the next SQL transaction.

## Examples

```omnis
Set current session {ORACLE2}
Logoff from host
Set current session {SYBASE2}
Logoff from host
```