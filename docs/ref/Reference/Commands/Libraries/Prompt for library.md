# Prompt for library

Prompts the end-user to select a library file to open. The internal name and startup procedure parameters of the library can be specified, along with options to control whether other libraries are closed and whether the startup procedure is called.

**Platform:** All

**Parameters:**
- `Do not close other libraries` - Optional flag to keep other open libraries open
- `Do not call startup procedure` - Optional flag to skip calling the startup procedure
- `internal-name` - Optional internal name for the library
- `parameter1, parameter2, ...` - Optional parameters to pass to the startup procedure

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Prompt for library [([Do not close other libraries][,Do not call startup procedure])] [{internal-name [(parameter1[,parameter2]...)]}]
```

## Description

This command displays a file selection dialog for the end-user to choose a library file to open.

If the internal name of an opened library is specified, a check is made to ensure the internal name is unique among the open libraries; a runtime error occurs if this is not the case. If no internal name is specified, the default internal name is the disk name of the file with the path name and suffix removed. For example, the internal name for `hd:myfiles:testlib.lbr` is `testlib`.

If an attempt is made to open a library which is already open, that library is closed and reopened. Please refer to the `Close library` command for the consequences of closing a library. If the user cancels the Select library dialog, the flag is cleared and no libraries are closed.

### Do not close other libraries

If the `Do not close other libraries` option is selected, all other open libraries remain open when a new library file is opened. If this option is not selected, all other open libraries are closed when the end-user opens a new library.

### Passwords

If the library does not need a master password, it is opened at the master level, otherwise the usual prompt for password dialog is opened. The library is closed and a flag false returned if this dialog is closed without a password being entered.

### Startup procedure

If the `Do not call startup procedure` option is specified, the startup procedure for the opened library is not called. Otherwise, the startup procedure is called and the parameters for the startup procedure are passed. The startup menu is installed only if the `Do not close other libraries` option is not specified.

## Examples

```omnis
Prompt for library {MyLbr (Param1)}
Prompt for library (Do not close other libraries) {SQLTool}
```