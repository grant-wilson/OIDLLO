SNA perform a shift-tab

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

SNA perform a shift-tab

This command moves the cursor to the preceding field. A typical window procedure might be:
If #AFTER & not(#CANCEL)

If (CODE >100)&(VALUE<30)
SNA perform a shift-tab
Quit to enter data

End If

End If

