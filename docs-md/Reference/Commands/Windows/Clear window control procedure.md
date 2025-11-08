Clear window control procedure

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

None
Clear window control procedure

This command clears the control procedure for the current window. Events continue to be passed to the
library control procedure if one is in force.
If #CLICK

; Edit current row
Set window control procedure 99
Enter data
If flag true

Call procedure 50 {SQL_Update}

End If
Clear window control procedure

End If

