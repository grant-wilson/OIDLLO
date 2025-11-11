# Build search list

This command builds a list containing the name of each search format in the current library.

**Platform:** All

**Parameters:** 
- `Clear list` (optional) - Clears the current list and redefines it to include only the `#S5` field

**Reversible:** YES (when the `Clear list` option is used)

**Flag affected:** YES (cleared if the value of `#LM` prevents a complete list from being built)

**Syntax:**
```omnis
Build search list [(Clear list)]
```

## Description

The list is built in the current list for which the columns must have been defined. The columns are:

**Column 1*** - Search format name  
**Column 2** - Description for search (if one has been entered)

*Column 1 only when the `Clear list` option is used: see below

The `Clear list` option clears the current list and redefines it to include only the `#S5` field. With the `Clear list` option, the command is reversible. The flag is cleared if the value of `#LM` prevents a complete list from being built.

## Examples

This example displays the names of the search formats:

```omnis
Set current list #L2
Build search list (Clear list)
; defines the list as containing #S5
For each line in list from 1 to #LN step 1
   Load from list
   OK message {#S5=[#S5]}
End For
```