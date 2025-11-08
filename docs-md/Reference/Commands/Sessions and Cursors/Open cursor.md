Open cursor

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Cursor name

Open cursor [{cursor-name}]

This command opens the specified cursor and executes any SQL statement set for that cursor. The cursor-
name must be a currently valid cursor, but when omitted the current cursor is used. The SQL statement to
be executed by this command can be passed to the named cursor using Declare cursor. This command is the
same as:
Set current cursor
Execute SQL script

