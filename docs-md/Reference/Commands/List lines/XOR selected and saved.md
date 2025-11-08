XOR selected and saved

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

XOR selected and saved [(All lines)] [{line-number}]

This command performs a logical XOR of the Saved selection with the Current selection. To allow
sophisticated manipulation of data via lists, a list can store two selection states for each line; the "Current"
and the "Saved" selection. The Current and Saved selections have nothing to do with saving data on the
disk; they are no more than labels for two sets of selections. The lists may be held in memory and never
saved to disk: they will still have a Current and Saved selection state for each line but they will be lost if not
saved. When a list is stored in the data file, both sets of selections are stored.

You can specify a particular line in the list by entering either a number or a calculation.

The XOR selected and saved command performs a logical XOR (exclusive OR) on the Saved and Current
state and puts the result into the Current selection. Hence, if either of the Current and Saved states is
selected, the Current state becomes selected, but if both states are equal, the resulting Current state will
become deselected. See the following table.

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
  D
  S
  S
  D

The All lines option performs the XOR for all lines of the current list. The flag is set by this command. The
following example selects the middle line of the list:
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
XOR selected and saved(s) (All lines)
Redraw lists

See Select list line(s), Deselect list line(s), Invert selection for line(s), Save selection for line(s), Restore
selection for line(s), Swap selected and saved, AND selected and saved, OR selected and saved.

