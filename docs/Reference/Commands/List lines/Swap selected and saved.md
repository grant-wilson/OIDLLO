Swap selected and saved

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

Swap selected and saved [(All lines)] [{line-number}]

This command swaps the Saved selection state and the Current selection state and sets the flag. To allow
sophisticated manipulation of data via lists, a list can store two selection states for each line; the "Current"
and the "Saved" selection. The Current and Saved selections have nothing to do with saving data on the
disk; they are no more than labels for two sets of selections. The lists may be held in memory and never
saved to disk: they will still have a Current and Saved selection state for each line but they will be lost if not
saved. When a list is stored in the data file, both sets of selections are stored.

The Swap selected and saved command allows the Saved selection state of the specified line (or All lines) to
be swapped with the Current set. You can specify a particular line in the list by entering either a number or
a calculation. The All lines option swaps the selection status for all lines of the current list. The following
example selects the middle line of the list:

Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat

Add line to list
Calculate #1 as #1+1

Until #1=6
Select list line(s) {3}
Save selection for line(s) (All lines)
Deselect list lines (All lines)
Swap selected and saved(s) (All lines)
Redraw lists

See Select list line(s), Deselect list line(s), Invert selection for line(s), Save selection for line(s), Restore
selection for line(s), Swap selected and saved, AND selected and saved, OR selected and saved, XOR
selected  and saved.

