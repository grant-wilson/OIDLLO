# Set hostname

Sets the name of the remote computer you wish to access.

**Platform:** All

**Parameters:** Server host name

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Set hostname {host-name}
```

This command sets the hostname of the remote computer you wish to access. The content of the logon parameters set up by the `Set hostname` command is server-specific.

## Examples

```omnis
Set username {SA}
Set password {Lion}
Set hostname {Serve300}
Logon to host
```