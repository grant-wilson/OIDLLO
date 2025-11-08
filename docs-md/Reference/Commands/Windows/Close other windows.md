Close other windows

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Close other windows

This command closes all but the top window. As windows are not automatically closed in Omnis, this
command is used to close all open windows except the top window.
Local variable LL (List)
Set current list LL
Define list %%S1,%%S2
Build list of open windows
Yes/No message {Do it the long way?}
If flag true

For each line in list from 1 to #LN step 1

Close window [lst(%%S1)]

End For

Else

Close other windows
; the easy way!

End If

