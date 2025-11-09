# Sort list

Sorts the current list according to the order specified by the current sort fields.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Sort list
```

## Description

This command sorts the current list in the order specified by the current sort fields. The `Set sort field` command can be used to set the sort fields. 

Note that lists have to be explicitly redrawn before the results of a sort can be viewed.

## Examples

```omnis
Set current list CUSTLIST
Define list {NAME,TOWN,CITY}
Set main file {FCUST}
Build list from file (Use search)
Clear sort fields
Set sort field NAME
Set sort field TOWN
Sort list
Redraw lists
; Note, Build list can use sort fields
```

## See also

- Build list from file
- Set sort field
- Define list
- Redraw lists