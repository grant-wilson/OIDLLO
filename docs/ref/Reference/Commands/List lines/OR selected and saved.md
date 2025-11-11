# OR selected and saved

Performs a logical OR operation between the Saved selection and the Current selection of a list.

**Platform:** All

**Parameters:**
- `line-number` â€” Line number (can be a calculation, default is current line)
- `All lines` â€” Applies the operation to all lines in the list

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
OR selected and saved [(All lines)] [{line-number}]
```

## Description

This command performs a logical OR of the Saved selection with the Current selection. To allow sophisticated manipulation of data via lists, a list can store two selection states for each line: the "Current" and the "Saved" selection. The Current and Saved selections have nothing to do with saving data on the disk; they are no more than labels for two sets of selections. The lists may be held in memory and never saved to disk: they will still have a Current and Saved selection state for each line but they will be lost if not saved. When a list is stored in the data file, both sets of selections are stored.

You can specify a particular line in the list by entering either a number or a calculation.

The `OR selected and saved` command performs a logical OR on the Saved and Current states and puts the result into the Current selection. Hence, if either or both the Current and Saved states are selected, the Current state becomes selected, but if both states are deselected, the resulting Current state will remain deselected.

### Logic Table

| Saved | Current | Resulting Current State |
|-------|---------|------------------------|
| S     | S       | S                      |
| D     | S       | S                      |
| S     | D       | S                      |
| D     | D       | D                      |

*(S=selected, D=deselected)*

The `All lines` option performs the OR on all lines of the current list.

## Examples

The following example selects all lines of the list:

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
OR selected and saved (All lines)
Redraw lists
```