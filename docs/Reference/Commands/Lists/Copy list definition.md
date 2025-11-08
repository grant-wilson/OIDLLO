Copy list definition

Platform:
Parameters:

All

Syntax:

Reversible:

NO
List name or number
¤ Clear list
Copy list definition list-name [(Clear list)]

Flag affected:

YES

This command redefines the column headings of the current list by copying the columns and data structure
from the specified list. If the current list contains data and you do not clear the list, no change is made to the
internal structure of the list; in this case, columns are neither added nor removed, merely renamed and the
command is similar to Redefine list.

When the current list is empty or the Clear list option chosen, the command is the equivalent to 'Define the
list so that it matches the specified list'. The Store long data option is copied from the specified list along
with all the other column definitions.

The list is specified using the name of the list; square brackets cannot be used although numbers 1 to 8 are
accepted as being equivalent to #L1 to #L8 respectively.

Set current list #L1
Define list {Field1Date, Field2Num, Field3Char}
Add line to list
Set current list #L2
Define list {Field4Date, Field5Num, Field6Char}
Add line to list
; Now change list #L2 definition to that of #L1
Copy list definition #L1 (Clear list)

See also Define list, Redefine list.

