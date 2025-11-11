# Restore selection for line(s)

This command copies the Saved selection state to the Current selection state and sets the flag.

**Platform:** All

**Parameters:**
- Line number (can be calculation, default is current line)
- All lines

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Restore selection for line(s) [(All lines)] [{line-number}]
```

## Description

To allow sophisticated manipulation of data via lists, a list can store two selection states for each line: the "Current" and the "Saved" selection. The Current and Saved selections have nothing to do with saving data on disk; they are no more than labels for two sets of selections. Lists may be held in memory and never saved to diskâ€”they will still have a Current and Saved selection state for each line, but these states will be lost if not saved. When a list is stored in the data file, both sets of selections are stored.

The `Restore selection for line(s)` command allows the Saved selection state of the specified line (or all lines) to be copied into the Current set. You can specify a particular line in the list either by entering a number or a calculation. You are required to redraw the list to refresh the state of the displayed list field. The `All lines` option restores the selection states for all lines of the current list.

## Examples

The following example selects the middle line of the list:

```omnis
Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat
    Add line to list
    Calculate #1 as #1+1
Until #1 = 6
Select list line(s) {3}
Save selection for line(s) (All lines)
Deselect list lines (All lines)
Restore selection for line(s) (All lines)
Redraw lists
```

## See also

- `Save selection for line(s)`
- `Select list line(s)`
- `Deselect list lines`