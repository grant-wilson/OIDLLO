Deselect list line(s)

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Line number (can be calculation, default is current line)
¤ All lines

Syntax:

Deselect list line(s) [(All lines)] [{line-number}]

This command deselects the specified list line. The specified line of the current list is deselected and is
shown without highlight on a window list field when redrawn. The line number parameter can be a
calculation. The All lines option deselects all lines of the current list. When a list is saved in the data file,
the line selection state is stored. The following example selects all but the middle line of the list:
Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat

Add line to list
Calculate #1 as #1+1

Until #1=6
Select list line(s) (All lines)
Deselect list line(s) {#LN/2}
; Rounds to 3
; Or we could use Deselect list line(s) 3

Redraw lists

