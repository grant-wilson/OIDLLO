# Swap lists

Swaps the definition and contents of the specified list with the current list.

**Platform:** All

**Parameters:** List name or number

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Swap lists list-name
```

This command swaps the definition and contents of the specified list with that of the current list and sets the flag. After this command, the current list contains the fields and data which were contained by the specified list, and the specified list contains the fields and data which were in the current list.

This command cannot be used to copy lists. To copy lists, use `Calculate LIST2 as LIST1`.

## Examples

```omnis
Local variable LIST1 (List)
Local variable LIST2 (List)
Set current list LIST1
Set main file {FNUMBERS}
Define list {NUM1,NUM2,BOOL1}
Build list from file
Swap lists LIST2
; LIST2 now contains definition and data from LIST1
; LIST1 is now empty
```

## See also

Define list, Merge lists, Clear list