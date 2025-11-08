Describe sessions

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Describe sessions

This command creates a select table that lists all the available sessions. There is one row for each open
session, that is, one row per cursor/session combination. You can read the select table into a list using the
Build list from select table command. The columns in the select table are as follows:

Column 1
Cursor name

Column 2
Session name

Column 3
Remote database

When you create multiple sessions, you can build a list of them as follows:
Format variable CLIST (List)
Format variable COL1 (Character)
Format variable COL2 (Character)
Format variable COL3 (Character)
Set current list CLIST
Define list {COL1,COL2,COL3}
Describe sessions
Build list from select table

See also Build list from select table.

