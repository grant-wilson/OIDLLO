Build export format list

All

Platform:
Parameters:
Syntax:

Reversible:
¤ Clear list

YES

Flag affected:

YES

Build export format list [(Clear list)]

This command builds a list containing the name of each export format. The list is built in the current list for
which the single column must have been defined. The column is

Column 1
Export format name

The Clear list option clears the current list and redefines it to include only the #S4 field. With this option,
the command becomes reversible. The flag is cleared if the value of #LM prevents a complete list from
being built.

This example displays the names of the export file formats.
Set current list #L2
Build export format list (Clear list)
; Defines the list as containing #S4
Calculate #L as 1
Load from list
Repeat

OK message {#S4=[#S4]}
Calculate #L as #L+1
Load from list

Until #L>#LN

