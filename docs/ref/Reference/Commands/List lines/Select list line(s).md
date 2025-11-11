# Select list line(s)

Selects one or more lines in the current list, causing them to be highlighted or checked in window list fields.

**Platform:** All

**Parameters:**
- Line number (can be calculation, default is current line)
- `All lines` - Selects all lines in the list

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Select list line(s) [(All lines)] [{line-number}]
```

## Description

This command selects the specified list line. The specified line of the current list is selected and is shown highlighted (or checked on popup lists) on any window list fields, provided that the field has the **Show selected lines** option enabled.

If the line number is not specified, the current list line is selected. The `All lines` option selects all lines of the current list.

`#L` is not affected by this command. When a list is saved in the data file, the line selection is stored.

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
Select list line(s) {#LN/2}
; Or we could use Select list line(s) 3
Redraw lists (Selection only)
```

## See Also

- Save selection for line(s)