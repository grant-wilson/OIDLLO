# Set search name

Sets the search format to be used with reports, Search list, and Find commands.

**Platform:** All

**Parameters:** `search-name` - Name of the search format to use (optional)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Set search name [{search-name}]
```

This command sets the search format to be used with reports, `Search list`, and `Find (using search)` commands. If no search format name is included, the current search is cleared. Search formats allow subsets of the records to be printed or worked on.

A `Find first (Use search)` command reads in the first record which matches the current search criterion and creates a Find table. Subsequent `Next` commands print out the records in the table.

If used within a reversible block, the search name reverts to its former setting when the procedure terminates.

## Examples

```omnis
; example 1
Set search name S_Area1
Set report name R_list
Print report (Use search)
```

```omnis
; example 2
Set search name S_Area2
Set main file {FORDERS}
Clear main & connected
Prepare for print
Find first (Use search)
;  Creates table of records which match
Repeat
  Print record
  Next
Until flag false
End print
```