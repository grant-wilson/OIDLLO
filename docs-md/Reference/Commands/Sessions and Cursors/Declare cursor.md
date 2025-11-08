Declare cursor

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Cursor name
SQL script

Syntax:

Declare cursor cursor-name for sql-script

This command defines a cursor for the current session and allows you to send a SQL statement. The Declare
cursor command takes a new cursor-name and a SQL-script for that cursor that is to be executed for the
current session. This command opens a session for the named cursor if one does not exist.

This command is the same as:
Set current cursor
Begin SQL script
SQL:
End SQL script

