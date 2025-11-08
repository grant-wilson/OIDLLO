SNA remain on current field

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

SNA remain on current field

This command throws away the current event being processed before it has time to be executed and remains
on the current field. The data entered in a particular field can be tested and if it is invalid, the SNA remain
on current field command can be used to stay on that field forcing the user to re-enter the data. A typical
field procedure could be:
If #AFTER

If CODE > 100

OK message {Invalid code please re-enter}
SNA remain on current field

End If

End If

