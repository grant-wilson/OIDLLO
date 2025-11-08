Open library

Platform:
Parameters:

All

Flag affected:

YES

NO

Reversible:
¤ Do not close other libraries
¤ Do not call startup procedure
Library name
Internal name
Password
Parameters list

Syntax:

Open library

[([Do not close other libraries][,Do not call startup procedure])]
{library-name[/internal-name[/password]] [(parameter1[,parameter2]...)]}

This command opens the specified library file and closes other libraries, if specified. The path name,
internal name, password, and startup procedure parameters of the library to be opened can be specified. If
the disk file with the specified path name cannot be opened or is not a valid library, the flag is cleared and
no libraries are closed. If the library opened is the only open library it becomes the "design library"; see Set
design library.

If the internal name of an opened library is specified, a check is made to ensure the internal name is unique
among the open libraries, and a runtime error occurs if this is not the case. If no internal name is specified,
the default internal name is the disk name of the file with the path name and suffix removed. For example,
the internal name for 'hd:myfiles:testlib.lbr' is 'testlib'.

Do not close other libraries
If you do not want to close other libraries, then the Do not close other libraries option must be specified.
Otherwise, all other open libraries are closed (see the Close library command for the consequences of
closing a library). If an attempt is made to open a library which is already open, that library is closed and
reopened.

Startup procedure
If the Do not call startup procedure option is specified, the startup procedure for the opened library is not
called. Otherwise, the startup procedure is called and the parameters for the startup procedure are passed.
The startup menu is installed only if the Do not close other libraries option is not specified (that is, all
other libraries are closed).

Passwords
If a password is specified, an attempt is made to open the library with that password. If it is not a valid
password or no password is specified, the library is opened in the usual way, that is, if the library does not
need a master password, it is opened at the master level; otherwise the usual prompt for password dialog is
opened (the library is closed and a flag false returned if this dialog is closed without a password being
entered).
Open library {MYLIB.LBR} (Param 1)
Open library (Do not close other libraries) {SQLTOOLS.LBR}

