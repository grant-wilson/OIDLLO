Prompt for library

Platform:
Parameters:

All

Flag affected:

YES

NO

Reversible:
¤ Do not close other libraries
¤ Do not call startup procedure
Internal name
Parameters list

Syntax:

Prompt for library

[([Do not close other libraries][,Do not call startup procedure])] [{internal-name
[(parameter1[,parameter2]...)]}]

This command prompts the end-user for a library file. The internal name and startup procedure parameters
of the library to be opened can be specified together with Do not close other libraries and Do not call
startup procedure options.

If the internal name of an opened library is specified, a check is made to ensure the internal name is unique
among the open libraries;  a runtime error occurs if this is not the case. If no internal name is specified, the
default internal name is the disk name of the file with the path name and suffix removed. For example, the
internal name for 'hd:myfiles:testlib.lbr' is 'testlib'.

If an attempt is made to open a library which is already open, that library is closed and reopened. Please
refer to the Close library command for the consequences of closing a library. If the user cancels the Select
library dialog, the flag is cleared and no libraries are closed.

Do not close other libraries
If the Do not close other libraries option is selected, then all other open libraries remain open when a new
library file is opened. If the Do not close other libraries option is not selected, then all other open libraries
are closed when the end-user opens a new library.

Passwords
If the library does not need a master password, it is opened at the master level, otherwise the usual prompt
for password dialog is opened. The library is closed and a flag false returned if this dialog is closed without
a password being entered.

Startup procedure
If the Do not call startup procedure option is specified, the startup procedure for the opened library is not
called. Otherwise, the startup procedure is called and the parameters for the startup procedure are passed.
The startup menu is installed only if the Do not close other libraries option is not specified.
Prompt for library {MyLbr (Param1)}
Prompt for library (Do not close other libraries) {SQLTool}

