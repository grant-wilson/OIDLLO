# Save selection for line(s)

This command saves the selection state of the specified line(s) in memory and sets the flag.

**Platform:** All

**Parameters:** 
- Line number (can be calculation, default is current line)
- `All lines` option

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Save selection for line(s) [(All lines)] [{line-number}]
```

## Description

To allow sophisticated manipulation of data via lists, a list can store two selection states for each line: the "Current" and the "Saved" selection. The Current and Saved selections have nothing to do with saving data on the disk; they are no more than labels for two sets of selections. Lists may be held in memory and never saved to disk; they will still have a Current and Saved selection state for each line, but these states will be lost if not saved. When a list is stored in the data file, both sets of selections are stored.

The `Save selection for line(s)` command allows the selection state of the specified line (or all lines) to be copied into the Saved set. You can specify a particular line in the list by entering either a number or a calculation. If the line number is not specified, the current line selection is saved. The `All lines` option saves the selection for all lines of the current list.

## Example

This example selects the middle line of the list:

```omnis
Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat
   Add line to list
   Calculate #1 as #1+1
Until #1=6
Select list line(s) (All lines)
Save selection for line(s) (All lines)
Invert selection for line(s) {#LN/2}
XOR selected and saved (All lines)
; 1 AND 1 gives 0, 1 AND 0 gives 1
Redraw lists
```

## See Also

- `XOR selected and saved`