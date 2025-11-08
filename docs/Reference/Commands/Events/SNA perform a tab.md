SNA perform a tab

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None
SNA perform a tab

This command moves the cursor to the next field. A window control procedure can be set up to trap OK
events and convert them into Tab events. For example
If #OK & not(#EF=8)
SNA perform a tab
Quit to enter data

End If

