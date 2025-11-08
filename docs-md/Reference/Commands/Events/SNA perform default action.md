SNA perform default action

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

SNA perform default action

This command cancels the effect of any earlier SNA commands: if none has been executed, there is no need
for SNA perform default action. The following procedure traps the Cancel event, turns it into an OK and
then returns to the default action, the original Cancel event.
If #CANCEL

SNA perform an OK
SNA perform default action

End If
; This procedure performs a Cancel

