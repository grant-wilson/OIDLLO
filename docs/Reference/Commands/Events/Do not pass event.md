Do not pass event

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Do not pass event

This command quits all procedures on the procedure stack until the currently executing Enter data is
reached. The default action for the current event is then carried out. It is used for optimizing event handling
procedures by preventing events from being "passed up" the event hierarchy.

This command behaves identically to the Quit to enter data command.

User events are first passed to the window field which receives the event, then are normally passed to the
window control procedure if one is running, and then to the library control procedure. If the window and
library control procedures are lengthy, they can add significant execution time to the processing of events on
a window.

If encountered in a window field procedure, Do not pass event prevents the event from being passed to the
window or library control procedure, and if encountered in a window control procedure, the event is not
passed on to the library control procedure. This can significantly improve performance in a library.

The following example could be used within a window field's procedure:
If #AFTER & not(len(LAST_NAME))

OK message (Sound bell) {Last name can't be empty: enter a name}
SNA remain on current field
Do not pass event

End If

The end-user is warned that he/she is not allowed to leave the LAST_NAME field empty, and the cursor
remains within the field, waiting for input. The Do not pass event command prevents further processing of
the event, because it is of no interest to the window control or library control procedures.

