SEA continue execution

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

SEA continue execution

This command continues procedure execution at the command following the command which called an
error handler; SEA stands for Set Error Action. Using it is, in effect, like saying "Error is acknowledged.
Now, skip over the error line and proceed with the succeeding good lines."

Using this command is similar to setting the go point in the debugger at L+1 where L is the error line. The
command is always used within an error handler. See Load error handler.
; Error handler to trap break key when
; waiting for semaphore
If #ERRCODE=KerrCantlock

Ok message {user canceled request for record lock}
SEA continue execution

End If
; Edit procedure must test flag to prevent error
; on update

