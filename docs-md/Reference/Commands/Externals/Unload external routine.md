Unload external routine

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Routine name or File name/routine name
Parameters list

Syntax:

Unload external routine [file-name/]routine-name  [(parameter1[,parameter2]...)]

This command unloads the specified external code from memory. If it is not already loaded or if it is not
found, then the flag is cleared and no action takes place. If no external is specified, all externals are
unloaded. All loaded external routines are unloaded when the library is closed or when the program quits.
Unload external routine {mathslib/sqroot}

See Load external routine for more information on external routines.

