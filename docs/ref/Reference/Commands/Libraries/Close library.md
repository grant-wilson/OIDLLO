# Close library

Closes an open library file by internal name, or closes all open library files if no name is specified.

**Platform:** All

**Parameters:** Internal name (default is all libraries)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Close library [{internal-name}]
```

This command closes the open library file with the specified internal name, or closes all open library files if no name is specified. It sets the flag if at least one library file is closed. It clears the flag and does nothing if the specified internal name does not correspond to an open library.

Note that the internal name for a library defaults to its physical file name from which the path and DOS extension has been removed. The `Open library` command also allows you to specify the internal name (see the example below).

Closing a library closes all windows, reports, and menus belonging to that library which are open or installed. It also disposes of the CRBs for the File formats and format variables belonging to that library, closes all lookup files opened by that library, and if there is a running procedure from that library on the stack, clears the procedure stack. If the procedure stack is cleared, the command following the current executing command will not execute, and it is not possible to test the flag value returned from the command.

## Examples

```omnis
Open library MYLIB.LBR
Open library YOURLIB.LBR/ALIAS
Close library MYLIB
Close library ALIAS
```