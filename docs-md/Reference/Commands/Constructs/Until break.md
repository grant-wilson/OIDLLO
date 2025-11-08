Until break

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Until break

This command terminates a repeat loop if the break command is detected unless the break key itself is
turned off with a Disable cancel test at loops command. The break command is the Ctrl-Break key in
Windows, or Cmnd-period on the Macintosh. The Until break command does not perform a test. The repeat
loop can be terminated by a Break to end of loop command within the loop.
Set main file {f_prices}
Disable cancel test at loops
Repeat

; the only way out of this loop is to enter a
Open window W_enter_price
Enter data
If PRICE=0

Break to end of loop

End If
Until break

See Break to end of loop, Disable cancel test at loops.

price of zero!

