# Set password

Sets the password for the remote database server.

**Platform:** All

**Parameters:** `password` - The password string for the remote database server

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Set password {password}
```

This command sets the password of the remote database server. This password should not be confused with any passwords required by the file server or operating system software. 

A simple logon sequence for a local ORACLE database is:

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