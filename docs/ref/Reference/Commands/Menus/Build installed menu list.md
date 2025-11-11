# Build installed menu list

Builds a list containing the name of each installed menu on the menu bar, starting from the left of the menu bar.

**Platform:** All

**Parameters:** Clear list (optional)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Build installed menu list [(Clear list)]
```

This command builds a list containing the name of each installed menu on the menu bar, starting from the left of the menu bar. The list is built in the current list for which the columns must have been defined. The columns are:

- **Column 1:** Installed menu name
- **Column 2:** Description for menu (if one has been entered)

*Note: Column 1 only when the Clear list option is used (see below)*

If menus from more than one library are present, then the menus from libraries other than the design library are prefixed with their library names, for example, `Lib.Menu`.

The `Clear list` option clears the current list and redefines it to include only the `#S5` field. With this option, the command becomes reversible. The flag is cleared if the command fails due to a shortage of memory. When a list is defined with `#S5`, it defaults to a 15 character column width and this may truncate the menu names.

## Examples

```omnis
; This example displays names of installed menus
Set current list #L2
Build installed menu list (Clear list)
; clear list option defines list as #S5
For each line in list from 1 to #LN step 1
   Load from list
   OK message {#S5 = [#S5]}
End For
```