End For

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

End For

This command ends a For loop. The two For loops For field value and For each line in list perform looping
type operations. The End For command terminates both these commands. The For each line in list
command operates on the current list. The matching End For also operates on the current list.
Unpredictable behavior will result if the current list is changed and not restored within the For/End For
construct.
For #1 from 1 to 10 step 2
; do something
End For
For each line in list from 1 to #LN step 2
; do something
End For

See also For field value and For each line in list.

