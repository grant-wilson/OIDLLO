Test for window open

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Window name

Test for window open {window-name}

This command checks that the specified window is open. If the window is open, Omnis sets the flag,
otherwise the flag is cleared. Windows are opened with the Open window command.
Test for window open {WHELP}
If flag false

Open window WHELP

End If

