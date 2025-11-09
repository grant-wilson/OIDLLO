# Build menu list

This command builds a list containing the name of each menu format in the current library. The list is built in the current list for which the columns must have been defined.

**Platform:** All

**Parameters:**
- `Clear list` (optional) - Clears the current list and redefines it to include only the `#S5` field. When used, the command becomes reversible.

**Reversible:** YES (when `Clear list` option is used)

**Flag affected:** YES (cleared if the value of `#LM` prevents a complete list from being built)

**Syntax:**
```omnis
Build menu list [(Clear list)]
```

## List Columns

The command populates the current list with the following columns:

**Column 1**  
Menu format name (only Column 1 when the `Clear list` option is used)

**Column 2**  
Description for menu (if one has been entered)

## Examples

This example displays the name of each menu format using an OK message:

```omnis
Set current list #L2
Build menu list (Clear list)
; defines the list as containing #S5
For each line in list from 1 to #LN step 1
   Load from list
   OK message {#S5=[#S5]}
End For
```