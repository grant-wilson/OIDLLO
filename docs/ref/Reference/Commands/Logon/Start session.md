# Start session

Loads a specified DA module and initializes communication between the current session and the remote database.

**Platform:** All

**Parameters:** DA Module file name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Start session {DA-module-name}
```

## Description

This command loads the specified DA module and initializes communication between the current session and the remote database. It takes the DA Module file name as the parameter. It is only necessary to supply this command once per server, or after using the `Quit session` command.

### DA Module name for Windows

On the Windows platform, `Start session {XYZ}` will cause Omnis to look for a dynamic link library named `XYZ.DLL`, which will be loaded and used as the interface between Omnis and the remote database. After a successful `Start session`, `Set hostname`, `Set username` and `Set password` are used to enter the parameters required to log onto the database and `Logon to host` then attempts to perform the logon.

The DLLs are placed in the EXTERNAL directory by the Omnis installer. The name of the Dynamic Link Library is given without the .DLL extension.

### DA Module name for the Macintosh

On the Macintosh, the DA Module is installed in the Omnis Extensions folder. The command loads the specified DA Module and initializes the communication with the workstation interface software or database code resource.

## Examples

```omnis
Start session {SQLINK}
```

```omnis
Start session {SQLSERVE}
```

```omnis
Start session {ORACLE}
```

```omnis
; You need plenty of memory for these...
Set current session {Server1}
Start session {O7DAL}
Set current session {Server2}
Start session {SQLINK}
Set current session {Server3}
Start session {ORACLE}
Set current session {Server4}
Start session {SQLSERVE}
; now log on to each server
```

## See also

- `Quit session`
- `Set hostname`
- `Set username`
- `Set password`
- `Logon to host`
- `Set current session`