Build open window list

All

Platform:
Parameters:
Syntax:

Reversible:
¤ Clear list

YES

Flag affected:

YES

Build open window list [(Clear list)]

This command builds a list containing the name of each open window, starting with the top window. The
format names are stored in the first column of the list and the window coordinates are stored in the second
to fifth columns. The list is built in the current list for which the columns must have been defined. The
columns are

Column 1*
Window format
name

Column 2
/left window
coordinate

Column 3
/top window
coordinate

Column 4
/right window
coordinate

Column 5
/bottom
window
coordinate

* Column 1 only when the Clear list option is used

If the Clear list option is specified, then the list will have only one #S5 column so the coordinates will not
be stored. Also, with the Clear list option selected, the command is reversible, that is, the list definition and
contents are restored when the procedure terminates. The flag is cleared if the command fails due to a
shortage of memory.

This example displays the names of the open windows.
Set current list #L2
Build open window list (Clear list)
; defines the list as containing #S5
For each line in list from 1 to #LN step 1

Load from list
OK message {#S5=[#S5]}

End For

