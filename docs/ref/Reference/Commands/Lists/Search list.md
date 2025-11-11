```markdown
# Search list

Searches the current list for field values that match the current search format and loads them into the Current Record Buffer.

**Platform:** All

**Parameters:**
- `From start` - Start search from the beginning of the list
- `Only test selected lines` - Restrict the list scan to selected lines only
- `Select matches (OR)` - Select all lines that match the search
- `Deselect non-matches (AND)` - Deselect all lines that do not match the search
- `Do Not Load Line` - Do not load the found line into the current record buffer

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Search list [([From start][,Only test selected lines]
             [,Select matches (OR)][,Deselect non-matches (AND)]
             [,Do Not Load Line])]
```

The search starts at the beginning of the list if `From start` is checked. Otherwise, the start line is `#L+1`, where `#L` is the current line.

If Omnis finds a line which matches the search format, then `#L` is set to that line number and the flag is set. If Omnis cannot find a matching line, then `#L` is set to 0 and the flag is cleared. If there is no current search format, then all lines are said to match and Omnis sets the flag.

When checked, the `Do Not Load Line` option ensures the line found by the search is not loaded into the current record buffer.

The `Only test selected lines` option restricts the list scan to selected lines only. 

If the `Select matches (OR)` option is checked, the command scans all the lines from `#L+1` to the end and selects all those which match the search; if you also use the `From start` option, the whole of the list is scanned, that is, the search starts at line 1. Lines which are already selected before the command is executed remain selected. This is equivalent to ORing the existing selected lines with the lines which match the search. `#L` is not affected.

If the `Deselect non-matches (AND)` option is used, the command scans all the lines from `#L+1` to the end and deselects all those which do not match the search; if you also use the `From start` option, the whole of the list is scanned, that is, the search starts at line 1. Lines which are already selected before the command is executed are deselected if they do not match the search, that is, the only lines left selected are those which were already selected and which match the search. This is equivalent to ANDing the existing selected lines with the lines which match the search. `#L` is not affected.

Using the `Select matches (OR)` and the `Deselect non-matches (AND)` options together alters the selection state so that matching lines are selected and non-matching lines are deselected. `#L` is not affected.

## Examples

This example selects line 3 of the list:

```omnis
Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat
   Add line to list
   Calculate #1 as #1+1
Until #1=6
Set search as calculation {#1=3|#1=1}
Search list (From start)
; #L is now 1
Search list (Select matches (OR))
; Selects line 3
Redraw lists
```
```