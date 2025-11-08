Select list line(s)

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

Select list line(s) [(All lines)] [{line-number}]

This command selects the specified list line. The specified line of the current list is selected and is shown
highlighted (or checked on popup lists) on any window list fields provided that the field has the Show
selected lines option on. If the line number is not specified, the current list line is selected. The All lines
option selects all lines of the current list. #L is not affected. When a list is saved in the data file, the line
selection is stored. The following example selects the middle line of the list:
Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat

Add line to list
Calculate #1 as #1+1

Until #1=6
Select list line(s) {#LN/2}
; Or we could use Select list line(s) 3
Redraw lists (Selection only)

See Save selection for line(s).

