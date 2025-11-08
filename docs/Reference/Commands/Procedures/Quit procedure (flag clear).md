Quit procedure (flag clear)

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

None

Quit procedure (flag clear)

This command quits the current procedure and clears the flag so that the calling procedure can take a
further action appropriate to the state of the flag. Normally a procedure ends with the state of the flag based
on the last command which affected the flag.

The following example illustrates the situation where each client in a data file can be deleted only if the
account is zero. If the procedure deletes an entry, the flag is True; otherwise, it is cleared by the Quit
procedure (flag clear) command.
If CLBALN <> 0

OK message (Sound bell) {This client cannot be deleted}
Quit procedure (flag clear)

Else If CLBALN= 0

Working message {Deleting [NAME]'s account}
Perform SQL {DELETE from CTABLE where C_CODE=@[C_CODE]}
If flag true

Quit procedure (flag set)

End If

End If

