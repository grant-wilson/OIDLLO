Test for program open

Platform: Win only
Parameters:
Syntax:

Reversible:

NO

Flag affected:

YES

Program name

Test for program open {program-name}

This command tests whether the specified program is running under Windows. The flag is set if the
specified program is running. The program name must be the program's module name which is usually, but
not necessarily, the same as its executable file name.
Test for program open {excel}
If flag false

Start program minimized {excel}

End If
; Now wait for it to start up

