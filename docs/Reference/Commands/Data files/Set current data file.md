Set current data file

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

Internal name (of data file)

Set current data file {internal-name}

This command sets the specified data file the "current" data file. If your procedures refer to file format
names without specifying the data file, it is essential to make the appropriate data file current before setting
a main file.
Open data file {Archive/DataA}
Open data file (Do not close other data) {MYDATA/DataC}
Set current data file {DataA}
Set main file {File1}
; a notation like File1.Field1 now
; refers to DataA.File1.Field1

See Set default data file.

