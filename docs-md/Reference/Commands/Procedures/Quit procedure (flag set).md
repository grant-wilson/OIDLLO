Quit procedure (flag set)

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

None

Quit procedure (flag set)

This command quits the current procedure and sets the flag so that the calling procedure can take a further
action appropriate to the state of the flag. Normally, a procedure ends with the state of the flag based on the
last command which affected the flag.
If CLBALN <> 0

OK message (Sound bell) {This client cannot be
 deleted}
Quit procedure (flag clear)

Else If CLBALN= 0

Working message {Deleting [NAME]'s account}
Delete
Quit procedure (flag set)

End If

