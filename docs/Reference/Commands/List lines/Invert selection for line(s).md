# Invert selection for line(s)

This command inverts the selection state of a line in a list, changing it from selected to deselected or vice-versa.

**Platform:** All

**Parameters:**
- Line number (can be a calculation, default is current line)
- `All lines` option to invert all lines

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Invert selection for line(s) [(All lines)] [{line-number}]
```

## Description

The `Invert selection for line(s)` command inverts the selection state of one or more lines in the current list. You can specify a particular line by entering either a number or a calculation. If no line number is given, the current line selection is inverted.

The `All lines` option inverts the selection states of all lines in the current list. The selection state can be displayed on the window by invoking the `Redraw lists (Selection only)` command.

When a list is saved in the data file, the selection state of each line is stored.

## Examples

The following example selects all but the middle line of the list:

```omnis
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
```