Close window

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Window name
Close window window-name

This command closes the specified window, generating an error if the window is not open. By testing the
message variable #TOTOP, a control procedure can detect when another window is brought to the top. The
following example shows how a general library control procedure can be used to handle the closing of
windows either by the mouse, procedure or standard menu option.
99. Library Control Procedure
-----------------------------
If #CLOSE & #EDATA

;  traps window closure by mouse click not by procedure
OK message {You can't close this window when in enter data}
SNA remain on current field
Quit to enter data

Else if #TOTOP  ;; traps all window-to-top events

Call procedure [#TOP]/51 {Top window}
; Initializes conditions for the new top window

End If

#CLOSE is not reported when a command or menu option closes a window. This can be a limitation and the
solution is to close the window using the Queue close command.

