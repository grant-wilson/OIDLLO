# Set username

Sets the username for logging onto a remote database server.

**Platform:** All

**Parameters:** `{user-name}` - The username string for database authentication

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Set username {user-name}
```

## Description

This command sets the username for logging onto a remote database server. The username is used in conjunction with the password when establishing a database connection.

For remote ORACLE servers, the username string format is:
```
username/password@driver_prefix:database_string
```

## Examples

A simple logon sequence for a local ORACLE database:

```omnis
Start session {ORACLE}
If flag true
    Set username {Scott}
    Set password {Tiger}
    Logon to host
    If flag false
        OK message {Error logging on: [sys(132)]}
    End If
Else
    OK message {Can't start ORACLE}
End If
```