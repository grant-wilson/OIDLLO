Swap lists

Platform:
Parameters:
Syntax:

All

Reversible:

NO
List name or number

Swap lists list-name

Flag affected:

YES

This command swaps the definition and contents of the specified list with that of the current list and sets the
flag. After this command, the current list contains the fields and data which were contained by the specified
list, and the specified list contains the fields and data which were in the current list.

This command cannot be used to copy lists. To do this use Calculate LIST2 as LIST1.
Local variable LIST1 (List)
Local variable LIST2 (List)
Set current list LIST1
Set main file {FNUMBERS}
Define list {NUM1,NUM2,BOOL1}
Build list from file
Swap lists LIST2
; LIST2 now contains definition and data from LIST1
; LIST1 is now empty

See Define list, Merge lists, Clear list.

