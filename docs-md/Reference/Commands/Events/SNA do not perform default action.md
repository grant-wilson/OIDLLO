SNA do not perform default action

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None
SNA do not perform default action

This command ignores and does not perform the default action for that event. SNA do not perform default
action is used to "swallow" an event, so that Omnis will not perform the default action and continue as if the
event had not occurred. For example, the following might be found within the Window Control procedure
for a data entry window:
If #CLOSE & #EDATA

OK message (Sound bell)

{Hit OK or Cancel before closing this window...}

SNA do not perform default action
; the default action would have
; been to close the window

End If

If the end-user attempts to close the window while in enter data mode, he/she is presented with an OK
message which tells him/her to hit OK or Cancel first. The SNA do not perform default action command
prevents the "close window" event from happening, so the window stays open.

This command behaves identically to the SNA remain on current field command.

