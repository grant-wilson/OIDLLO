# Build open window list

This command builds a list containing the name of each open window, starting with the top window. The format names are stored in the first column of the list, and the window coordinates are stored in the second to fifth columns.

**Platform:** All

**Parameters:**
- `Clear list` (optional) - When specified, the list contains only window names without coordinates

**Reversible:** YES (when `Clear list` option is used)

**Flag affected:** YES

**Syntax:**
```omnis
Build open window list [(Clear list)]
```

## Description

The list is built in the current list for which the columns must have been defined. By default, the command populates five columns with the following structure:

| Column | Contents |
|--------|----------|
| Column 1 | Window format name |
| Column 2 | Left window coordinate |
| Column 3 | Top window coordinate |
| Column 4 | Right window coordinate |
| Column 5 | Bottom window coordinate |

### Clear list option

If the `Clear list` option is specified, the list will have only one `#S5` column containing the window format name, so the coordinates will not be stored. With the `Clear list` option selected, the command is reversibleâ€”the list definition and contents are restored when the procedure terminates.

The flag is cleared if the command fails due to a shortage of memory.

## Examples

This example displays the names of the open windows:

```omnis
Set current list #L2
Build open window list (Clear list)
; defines the list as containing #S5
For each line in list from 1 to #LN step 1
    Load from list
    OK message {#S5=[#S5]}
End For
```