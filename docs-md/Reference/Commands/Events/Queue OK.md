Queue OK

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Queue OK

This command queues an "OK" event. It simulates the user clicking on the OK button or pressing the Enter
key.
; example 1
; This field procedure traps the Tab event
; and issues an OK event
If #TAB

Queue OK

End If
; example 2
If #CLOSE&#EDATA

SNA do not perform default action
Queue OK
; this finishes Enter data nicely
Queue close

End If

