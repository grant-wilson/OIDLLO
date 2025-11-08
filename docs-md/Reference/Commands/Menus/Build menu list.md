Build menu list

All

Platform:
Parameters:
Syntax:

Reversible:
¤ Clear list

Build menu list [(Clear list)]

YES

Flag affected:

YES

This command builds a list containing the name of each menu format in the current library. The list is built
in the current list for which the columns must have been defined. The columns are

Column 1*
Menu format name
* Column 1 only when the Clear list option is used: see below

Column 2
Description for menu (if one has been entered)

The Clear list option clears the current list and redefines it to include only the #S5 field. With this option,
the command becomes reversible. The flag is cleared if the value of #LM prevents a complete list from
being built.

This example displays the name of each menu format using an OK message.
Set current list #L2
Build menu list (Clear list)
; defines the list as containing #S5
For each line in list from 1 to #LN step 1

Load from list
OK message {#S5=[#S5]}

End For

