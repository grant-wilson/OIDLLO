Set return value

All

Platform:
Parameters:
Syntax:

Reversible:

NO
Value or calculation

Set return value {calculation}

Flag affected:

NO

This command sets up a return value to be passed to the calling procedure. If the procedure is called by Call
procedure with return value, a field will have been set up to take the value calculated by this command. If
called by a Call procedure, the return value is ignored. The returned value can be of any data type, the
conversions are carried out automatically if required.
60. STARTUP
-----------
; this procedure returns the last day of the
; current month as a number
Set return value {31}
If dtm(#D)='February'

Set return value {28+ (mod(dty(#D),4)=0)}
Else If (dtm(#D)='April')|(dtm(#D)='June')|
(dtm(#D)='September')|(dtm(#D)='November')

Set return value {30}

End If

