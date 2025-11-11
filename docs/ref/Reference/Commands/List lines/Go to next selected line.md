# Go to next selected line

Sets the current line (`#L`) for the current list (`#CLIST`) equal to the next selected line in that list.

**Platform:** All

**Parameters:**
- `From start` â€” Start scanning from the beginning of the list
- `Backwards` â€” Scan the list in descending order

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Go to next selected line [([From start][,Backwards])]
```

This command scans a list for selected lines and goes to the first one it finds. It steps through the list starting at the current line (if no options are selected) until a selected line is found. When a selected line is located, `#L` is set equal to that line number. If no selected line can be found, the flag is cleared and `#L` is unchanged.

The `Backwards` option causes the list to be searched in descending order. The `From start` option causes the list to be searched from the start. If both options `Backwards` and `From start` are selected, the list is searched from the end.

## Examples

The following example loads a list with values 1 to 5 and then ends with values: 3, 2, 3, 4, 3:

```omnis
Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat
  Add line to list
  Calculate #1 as #1+1
Until #1=6
Calculate #L as 3
Load from list
; Transfers value 3 from list to #1 in the CRB
Select list line(s) {1}
Select list line(s) {5}
Go to next selected line (From start)
; Selects line 1
Replace line in list
; takes the value of #1 (that is, 3) and uses it
; to replace the value in line 1 of the list
Go to next selected line
; Selects line 5
Replace line in list
Redraw lists
```