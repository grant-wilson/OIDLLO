```markdown
# Set current list

Sets the reference name for the list to be processed in subsequent list commands.

**Platform:** All

**Parameters:** List name or number

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set current list list-name
```

## Description

This command sets the reference name for the list to be processed in subsequent list commands. Any type of list can be made the "current" list. 

If the command is used as part of a reversible command block, the current list reverts to its former value when the procedure containing the reversible block finishes.

## Examples

```omnis
Set current list %LIST3
Define list {ASSIGNDATE,FIRST_NAME,LAST_NAME}
Set main file {F_ASSIGN}
Build list from file on PRCODE (Exact match)
```

```omnis
Local variable VLIST (List)
Set current list VLIST
Define list {ASSIGNDATE,FIRST_NAME,LAST_NAME}
Set search as calculation {PRCODE>200}
Merge list %LIST3 (Use search)
```

## See also

Build list, Define list
```