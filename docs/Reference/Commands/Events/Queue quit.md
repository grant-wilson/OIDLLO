Queue quit

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Queue quit

This command queues a quit event. It simulates the user selecting the Exit/Quit option in the File menu. In
enter data mode, a Queue Ok or Queue Cancel should precede a Queue quit to close the enter data correctly.
; Button procedure to terminate data entry and
; quit
If flag true
Queue OK
Queue quit

Else

Queue cancel
Close top window

End If

