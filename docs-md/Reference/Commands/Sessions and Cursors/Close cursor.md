Close cursor

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Cursor name

Close cursor [{cursor-name}]

This command closes the named cursor. If cursor-name is not given the current cursor is closed. If there is
only one remaining cursor in the session this command quits the session. It is the same as:
Set current cursor {SQL_1}
Quit cursor(s) (Current)

