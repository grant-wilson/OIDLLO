SEA report fatal error

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

SEA report fatal error

This command causes the default action for a fatal error to occur; SEA stands for Set Error Action. If the
debugger is available, it is invoked. Otherwise, execution halts with an error message. This command, like
the other SEA commands, should only be used from within an error handler. The SEA commands
determine the behavior following fatal or warning errors. See Load error handler.
; This causes a warning error to generate
; the same action as a fatal error
If #ERRCODE= KerrUnqindex

; KerrUnqindex is a warning error code
SEA report fatal error
; Replace with your own procedure for final version

End If

