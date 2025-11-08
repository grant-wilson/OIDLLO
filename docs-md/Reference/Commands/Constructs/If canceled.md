If canceled

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

If canceled

This command tests whether a Cancel function has been selected and branches if false. The condition is true
if either a working message Cancel button is clicked, or the Escape key (in Windows) or Cmnd-period (on
the Macintosh) is pressed. The condition is false if none of these events happens. If Enable cancel test at
loops is switched on, a loop may detect a Cancel and quit all procedures before it is detected by an If
canceled command.
Disable cancel test at loops
Working message (Cancel box)
Repeat

Redraw working message
If canceled

Sound bell
OK message {Procedure Terminated.}
Quit procedure

End If

Until flag false

See Disable cancel test at loops.

