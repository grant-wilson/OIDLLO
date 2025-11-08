If flag false

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

If flag false

This command is used to implement a branch or change of processing order within a procedure depending
on the result of the previous command. It tests the flag and if it is false, the commands following the If flag
false are executed. However, if the flag is true, control branches to the next Else, Else If or End If in the
procedure.
Test for window open {w_calendar_date}
; If the window is closed, flag will be false
If flag false

Set main file {f_constant}
Clear main file
Next
End If

