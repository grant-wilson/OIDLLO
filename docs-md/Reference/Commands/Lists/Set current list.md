Set current list

All

Platform:
Parameters:
Syntax:

Reversible:

YES
List name or number

Set current list list-name

Flag affected:

NO

This command sets the reference name for the list to be processed in the subsequent list commands; any
type of list can be made the "current" list. If the command is used as part of a reversible command block, the
current list reverts to its former value when the procedure containing the reversible block finishes.
Set current list %LIST3
Define list {ASSIGNDATE,FIRST_NAME,LAST_NAME}
Set main file {F_ASSIGN}
Build list from file on PRCODE (Exact match)
Local variable VLIST (List)
Set current list VLIST
Define list {ASSIGNDATE,FIRST_NAME,LAST_NAME}
Set search as calculation {PRCODE>200}
Merge list %LIST3 (Use search)

See Build list, Define list.

