Build file list

Platform:
Parameters:
Syntax:

All

Reversible:
¤ Clear list
Build file list [(Clear list)]

YES

Flag affected:

YES

This command builds a list containing the name of each file format in the current library. The list is built in
the current list for which the columns must have been defined. The columns are

Column 1*
File format name
* Column 1 only when the Clear list option is used: see below

Column 2
Description for file (if one has been entered)

The Clear list option clears the current list and redefines it to include only the #S5 field. With this option
the command becomes reversible, that is, the original contents of the list are restored. The flag is cleared if
the value of #LM prevents a complete list from being built.
; this displays the names of the file formats
Set current list #L2
Build file list (Clear list)
; Clear list option defines the list column as #S5
For each line in list from 1 to #LN step 1

Load from list
OK message {File name = [#S5]}

End For

