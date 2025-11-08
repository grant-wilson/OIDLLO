If flag true

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

If flag true

This command is used to implement a branch or change of processing order within a procedure depending
on the result of the previous command. It tests the flag and if it is true, the commands following the If flag
true are executed. However, if the flag is false, control branches to the next Else, Else If or End If in the
procedure.
Open window w_calendar
Enter data
If flag true

Open window w_schedule
Enter data
Close window w_schedule

End If

