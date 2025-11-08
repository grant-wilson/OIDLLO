Build window list

All

Platform:
Parameters:
Syntax:

Reversible:
¤ Clear list

Build window list [(Clear list)]

YES

Flag affected:

YES

This command builds a list containing the name of each window format in the current library. The list is
built in the current list for which the columns must have been defined. The columns are

Column 1*
Window format name

Column 2
Description for window (if one has
been entered)

* Column 1 only when the Clear list option is used: see below

The Clear list option clears the current list and redefines it to include only the #S5 field. With the Clear
list option, the command becomes reversible. The flag is cleared if the value of #LM prevents a complete
list from being built.  The following example displays the name of each window format using an OK
message.

Set current list #L2
Build window list (Clear list)
; clear list option defines list as containing #S5
For each line in list from 1 to #LN step 1

Load from list
OK message {#S5=[#S5]}

End For

