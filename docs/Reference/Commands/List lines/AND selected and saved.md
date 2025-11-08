AND selected and saved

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

AND selected and saved [(All lines)] [{line-number}]

This command performs a logical AND of the Saved selection with the Current selection. To allow
sophisticated manipulation of data via lists, a list can store two selection states for each line; the "Current"
and the "Saved" selection. The Current and Saved selections have nothing to do with saving data on the
disk; they are no more than labels for two sets of selections. The lists may be held in memory and never
saved to disk: they will still have a Current and Saved selection state for each line but they will be lost if not
saved. When a list is stored in the data file, both sets of selections are stored.

The list data structure contains the column definitions, the field values for each line of the list, the current
selected status and saved selected status for each line, #L, #LN and #LM.

You can specify a particular line in the list by entering either a number or a calculation.

The AND selected and saved command performs a logical AND on the saved and current state, and puts the
result into the Current selection. Hence, for a particular line, if both the Current and Saved states are
selected, the Current state remains selected, but if either or both states are deselected, the resulting Current
state will become deselected. See the following table.

Logic Table (S=selected, D=deselected)

Saved
  S
  D
  S
  D

Current
  S
  S
  D
  D

Resulting Current State
  S
  D
  D
  D

The All lines option performs the AND for all lines of the current list. The following example selects all but
the middle line of the list:
Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat

Add line to list
Calculate #1 as #1+1

Until #1=6
Select list line(s) (All lines)
Save selection for line(s) (All lines)
Invert selection for line(s) {3}
AND selected and saved (All lines)
Redraw lists

