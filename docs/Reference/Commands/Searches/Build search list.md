Build search list

All

Platform:
Parameters:
Syntax:

Reversible:
¤ Clear list

Build search list [(Clear list)]

YES

Flag affected:

YES

This command builds a list containing the name of each search format in the current library. The list is built
in the current list for which the columns must have been defined. The columns are

Column 1*
Search format name
* Column 1 only when the Clear list option is used: see below

Column 2
Description for search (if one has been entered)

The Clear list option clears the current list and redefines it to include only the #S5 field. With the Clear
list option, the command is reversible. The flag is cleared if the value of #LM prevents a complete list from
being built.

This example displays the names of the search formats.
Set current list #L2
Build search list (Clear list)
; defines the list as containing #S5
For each line in list from 1 to #LN step 1

Load from list
OK message {#S5=[#S5]}

End For

