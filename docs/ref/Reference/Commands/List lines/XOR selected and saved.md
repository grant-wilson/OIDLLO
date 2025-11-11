# XOR selected and saved

Performs a logical XOR (exclusive OR) operation between the Saved selection and the Current selection of list lines.

**Platform:** All

**Parameters:**
- Line number (can be a calculation, default is current line)
- `All lines` - Applies the operation to all lines in the list

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
XOR selected and saved [(All lines)] [{line-number}]
```

This command performs a logical XOR of the Saved selection with the Current selection. To allow sophisticated manipulation of data via lists, a list can store two selection states for each line: the "Current" and the "Saved" selection. The Current and Saved selections have nothing to do with saving data on disk; they are no more than labels for two sets of selections. Lists may be held in memory and never saved to diskâ€”they will still have a Current and Saved selection state for each line, but these states will be lost if not saved. When a list is stored in the data file, both sets of selections are stored.

You can specify a particular line in the list by entering either a number or a calculation.

The `XOR selected and saved` command performs a logical XOR (exclusive OR) on the Saved and Current state and puts the result into the Current selection. If either the Current or Saved state is selected (but not both), the Current state becomes selected. If both states are equal, the resulting Current state becomes deselected.

**Logic Table:**

| Saved | Current | Resulting Current State |
|-------|---------|-------------------------|
| S     | S       | D                       |
| D     | S       | S                       |
| S     | D       | S                       |
| D     | D       | D                       |

*(S=selected, D=deselected)*

The `All lines` option performs the XOR operation for all lines of the current list. The flag is set by this command.

## Examples

The following example selects the middle line of the list:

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
Invert selection for line(s) {3}
XOR selected and saved (All lines)
Redraw lists
```

## See also

`Select list line(s)`, `Deselect list line(s)`, `Invert selection for line(s)`, `Save selection for line(s)`, `Restore selection for line(s)`, `Swap selected and saved`, `AND selected and saved`, `OR selected and saved`