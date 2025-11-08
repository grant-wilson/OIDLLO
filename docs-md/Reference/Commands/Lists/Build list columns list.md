Build list columns list

Platform:
Parameters:

All

Reversible:

YES

Flag affected:

YES

List name or number (default is the current list)
¤ Clear list

Syntax:

Build list columns list [list-name] [(Clear list)]

This command builds a list containing the column definitions of a specified list. With this, for example, you
could design general purpose list handling procedures. The names and column data types are compiled into
the current list. The current list column headings are ignored, but to obtain all the available information,
the list can be defined with two columns, that is, character fields. If the current list contains only one
column, the field names alone are compiled and placed in the first column.

The Clear list option clears and defines the current list to contain one column, #S5. If the command is in a
reversible block, the list contents are returned to their former values when the procedure terminates.

The flag is cleared if the value of #LM prevents a complete list from being built. See the following example.

The following procedure and the list of data it loads into the list illustrate the typical values produced:
Set current list #L8
Define list {PO_DATE, PO_NUMBER, PO_BATCHED, SU_CONTACT, IT_UNITPRICE}
Set current list #L1
Define list {#S2,#S3}
Build list columns list #L8

; Here are the values for #L1:

#S2
PO_DATE
PO_NUMBER
PO_BATCHED
SU_CONTACT
IT_UNITPRICE

#S3
Short date 2000..2099
Character 15
Boolean
Character 30
Number 2 dp

To try this one out, execute the procedure and then right button click (or Option-click on the Macintosh) on
each list name to display the Field popup menu. The first option in the menu displays the values in the list.

