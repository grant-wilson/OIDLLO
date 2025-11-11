# Build file list

This command builds a list containing the name and description of each file format in the current library.

**Platform:** All

**Parameters:** 
- `Clear list` (optional) - Clears the current list and redefines it to include only the `#S5` field

**Reversible:** YES (when `Clear list` option is used)

**Flag affected:** YES

**Syntax:**
```omnis
Build file list [(Clear list)]
```

## Description

This command builds a list containing the name of each file format in the current library. The list is built in the current list for which the columns must have been defined.

### List Columns

When used without the `Clear list` option:

- **Column 1** - File format name
- **Column 2** - Description for file (if one has been entered)

When used with the `Clear list` option:

- **Column 1** - File format name (as `#S5`)

The `Clear list` option clears the current list and redefines it to include only the `#S5` field. With this option the command becomes reversible, that is, the original contents of the list are restored. 

The flag is cleared if the value of `#LM` prevents a complete list from being built.

## Examples

```omnis
; this displays the names of the file formats
Set current list #L2
Build file list (Clear list)
; Clear list option defines the list column as #S5
For each line in list from 1 to #LN step 1
    Load from list
    OK message {File name = [#S5]}
End For
```