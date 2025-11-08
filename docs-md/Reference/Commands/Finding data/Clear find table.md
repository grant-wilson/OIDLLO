Clear find table

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Clear find table

This command clears the Find table for the current main file. The Clear find table command clears the Find
table and releases the memory it used up.

When a Find or Next/Previous command is encountered, Omnis uses the Index, Search and Sort field
parameters to create a table of records (similar to a SQL Select table). This may simply be an existing index,
in which case no further processing takes place, or if there is a search and/or sort condition, a file may be
scanned and a selection of records sorted in memory. For a large file, a substantial amount of RAM may be
used up.
Set main file {FCLIENT}
Set sort field TOWN
Set sort field COUNTRY
Find first on CCODE (Use sort)
Call procedure MENUNAME/1 {Process table}
Clear find table

