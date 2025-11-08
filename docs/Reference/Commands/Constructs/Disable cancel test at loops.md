Disable cancel test at loops

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

None

Disable cancel test at loops

This command prevents Omnis from quitting a loop when the user presses Ctrl-Break in Windows or
Cmnd-period on the Macintosh. Normally, when a Repeat or While command is executed, Omnis tests for a
break command. Also, periodic Cancel tests are performed during lengthy commands such as searches and
Build lists. The Disable cancel test at loops command is used to turn off the test when updating files, for
example.

Cancel keys and clicks on a Cancel pushbutton are ignored even if a working message with a Cancel box is
included in the procedure. The If canceled command can be used to include an explicit check for Cancel
within the loop.  The command is reversed with an Enable cancel test at loops command, whenever a new
library is selected, or if placed in a reversible block.
; This deletes all records where code = 'ABC'
Calculate CODE as 'ABC'
Find on CODE
Disable cancel test at loops
While flag true

Working message (Repeat count)
Delete

Next on CODE (Exact match)

End While

