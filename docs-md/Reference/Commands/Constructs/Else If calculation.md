Else If calculation

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Calculation

Else If calculation

This command is used after an If command to mark the beginning of some commands which are carried out
if the condition in the preceding If command is false, or the calculation in the Else If command is true.

In the example below, the value of SEX is tested against the condition specified in the If statement. If the
condition fails, control branches to the first Else If statement in the procedure. If the condition again fails,
control branches to the Else command.
If SEX='M'

OK Message {Record is MALE}

Else If SEX='F'

OK Message {Record is FEMALE}

Else

OK Message {Sex unknown for this record}

End If

See also Else, If calculation.

