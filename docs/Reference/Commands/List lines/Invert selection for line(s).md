Invert selection for line(s)

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Line number (can be a calculation, default is current line)
¤ All lines

Syntax:

Invert selection for line(s) [(All lines)] [{line-number}]

This command inverts the selection state of a line, that is, from selected to deselected or vice-versa. You can
specify a particular line in the list by entering either a number or a calculation. The selection state can be
shown on the window by invoking the Redraw lists (Selection only) command. The All lines option inverts
the selection states of all lines of the current list. If no line number is given, the current line selection is
inverted. When a list is saved in the data file, the selection state of each line is stored. The following
example selects all but the middle line of the list:
Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat

Add line to list
Calculate #1 as #1+1

Until #1=6
Select list line(s) (All lines)
Invert selection for line(s) {#LN/2}
; Or use Invert selection for line(s) {3}

Redraw lists

