SEA repeat command

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

SEA repeat command

This command attempts to repeat the command that caused an error; SEA stands for Set Error Action. This
is most useful after an out of memory condition. The command is always used within an error handler. It is
your responsibility to ensure that an endless looping situation between the error handler and the command
is not created. Also, you must ensure that any side effects of the original execution of the command which
caused the error are taken into account. See Load error handler.
; error handler traps attempt to edit locked
; record and the user presses break key
If #ERRCODE= kerrCantlock

Yes/No message {Cancel edit}
If flag true

Quit all procedures

Else

SEA repeat command

End If

End If

