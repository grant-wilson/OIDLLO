# Logon to host

Issues a logon to the current session using previously configured connection parameters.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Logon to host
```

## Description

This command issues a logon to the current session. If you have correctly supplied the `Set hostname`, `Set username`, and `Set password` commands, Omnis will log onto the remote computer and initialize communications with the server.

There are some important differences in the way the logon parameters are specified for different servers, and you should refer to the Omnis Developer's Guide for details.

## Examples

```omnis
Set username {SA}
Set password {Lion}
Set hostname {Serve300}
Logon to host
If flag false
    OK message {Logon failed}
Else
    OK message {Logon was successful}
End If
```