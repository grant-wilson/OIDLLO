Redraw lists

Platform:
Parameters:

All

NO

Flag affected:

NO

Reversible:
¤ All windows
¤ All lists
¤ Selection only

Syntax:

Redraw lists [([All windows][,All lists][,Selection only])]

This command redraws the current list window field or all list fields. It updates the display of the current
list field after a line has been deleted, changed or a new one inserted, so that the screen list reflects the
changes. When Omnis executes Redraw lists, the selected line is scrolled into view and the visible lines
recalculated.

Omnis can execute a Redraw lists command for all open windows and for all lists. If neither option is
selected, only the fields on the top window which display the current list are redrawn.

The Selection only option causes the redraw to affect only the highlighting of the selected lines, the
contents are not redrawn.

Local fields and Tables
Omnis also redraws any fields which are local to the list field so that they will display the new values. It
also redraws the tables associated with the current list.

See the following example.

Open window LAYOUT
Set current list #L1
Define list {#1,#S1}
Calculate #10 as 42
Add line to list {(#10,CHR(#10))}
Redraw lists

