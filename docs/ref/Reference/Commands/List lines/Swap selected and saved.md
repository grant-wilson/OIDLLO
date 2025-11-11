# Swap selected and saved

This command swaps the Saved selection state and the Current selection state for list lines and sets the flag. To allow sophisticated manipulation of data via lists, a list can store two selection states for each line: the "Current" and the "Saved" selection. The Current and Saved selections have nothing to do with saving data on disk; they are simply labels for two sets of selections. Lists may be held in memory and never saved to diskâ€”they will still have a Current and Saved selection state for each line, but these states will be lost if not saved. When a list is stored in the data file, both sets of selections are stored.

**Platform:** All

**Parameters:**
- Line number (can be calculation, default is current line)
- `All lines` â€“ Swaps selection status for all lines

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Swap selected and saved [(All lines)] [{line-number}]
```

The `Swap selected and saved` command allows the Saved selection state of the specified line (or all lines) to be swapped with the Current selection state. You can specify a particular line in the list by entering either a number or a calculation. The `All lines` option swaps the selection status for all lines of the current list.

## Example

The following example selects the middle line of the list:

```omnis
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
```

## See also

`Select list line(s)`, `Deselect list line(s)`, `Invert selection for line(s)`, `Save selection for line(s)`, `Restore selection for line(s)`, `Swap selected and saved`, `AND selected and saved`, `OR selected and saved`, `XOR selected and saved`