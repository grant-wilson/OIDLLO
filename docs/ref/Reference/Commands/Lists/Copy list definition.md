# Copy list definition

Copies the column definitions and data structure from a specified list to redefine the current list.

**Platform:** All

**Parameters:**
- List name or number - The source list whose definition will be copied
- Clear list - Optional flag to clear the current list before copying

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Copy list definition list-name [(Clear list)]
```

## Description

This command redefines the column headings of the current list by copying the columns and data structure from the specified list. The behavior differs depending on whether the current list contains data and whether the Clear list option is used:

**When the current list contains data and Clear list is NOT specified:**
No change is made to the internal structure of the list. Columns are neither added nor removed, merely renamed. In this case, the command behaves similarly to `Redefine list`.

**When the current list is empty OR Clear list is specified:**
The command redefines the list so that it matches the specified list completely. The Store long data option is copied from the specified list along with all other column definitions.

The list is specified using the name of the list. Square brackets cannot be used, although numbers 1 to 8 are accepted as being equivalent to `#L1` to `#L8` respectively.

## Examples

```omnis
Set current list #L1
Define list {Field1Date, Field2Num, Field3Char}
Add line to list
Set current list #L2
Define list {Field4Date, Field5Num, Field6Char}
Add line to list
; Now change list #L2 definition to that of #L1
Copy list definition #L1 (Clear list)
```

## See also

Define list, Redefine list