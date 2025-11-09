# Delete selected lines

Deletes all selected lines from the current list in memory.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Delete selected lines
```

This command deletes all the selected lines from the current list. This is carried out in memory and has no effect on the lists stored in the data file unless a `Prepare for Edit/Update` command is performed. 

`#L` is unaffected unless it is left at a value beyond the end of the list, in which case it is set to `#LN`.

## Examples

The following example results in a list of one line, with a value of 3 stored in it:

```omnis
Set current list #L1
Define list {#1}
Calculate #1 as 1
Repeat
  Add line to list                    ;; Adds lines to end of list
  Calculate #1 as #1+1
Until #1=6
Select list line(s) (All lines)       ;; Selects all the lines
Invert selection for line(s) {3}
Delete selected lines
Redraw lists                          ;; Deletes all but line 3
```