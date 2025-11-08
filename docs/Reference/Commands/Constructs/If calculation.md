If calculation

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Calculation

If calculation

This command tests the result of the calculation and branches if zero. If the result of the calculation is non-
zero, the result of the test will be true; a result of zero is interpreted as false. As with all If commands,
control passes to the following command in the procedure if the result is true; otherwise, control branches to
the next End If, Else or Else If in the procedure.
; This procedure is for a data entry window field
If CODE = 0 & #AFTER

Sound bell
SNA remain on current field

End If

