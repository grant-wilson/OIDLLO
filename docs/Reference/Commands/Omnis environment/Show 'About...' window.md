Show 'About...' window

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Show 'About...' window

This command displays the "About..." window which is available as an option in the File  menu in
Windows or the Apple menu on the Macintosh. The "About..." window contains information about the
current program including the version number, serial number, version number and user-name.

The "About..." screen can be changed with the Set 'About...' procedure command. For example
Show 'About...' window
; Now redefine the 'About...' procedure
Set 'About...' procedure HELP/3 {About this demo}
; Now the only way to see the original 'About' is
; to execute another Show 'About...' window

