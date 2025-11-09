# Build window list

This command builds a list containing the name of each window format in the current library.

**Platform:** All

**Parameters:** Clear list (optional)

**Reversible:** YES (when Clear list option is used)

**Flag affected:** YES

**Syntax:**

```omnis
Build window list [(Clear list)]
```

## Description

This command builds a list containing the name of each window format in the current library. The list is built in the current list for which the columns must have been defined.

The columns are:

- **Column 1**: Window format name
- **Column 2**: Description for window (if one has been entered)

*Note: Only Column 1 is present when the Clear list option is used (see below).*

The `Clear list` option clears the current list and redefines it to include only the `#S5` field. With the Clear list option, the command becomes reversible.

The flag is cleared if the value of `#LM` prevents a complete list from being built.

## Examples

The following example displays the name of each window format using an OK message:

```omnis
Set current list #L2
Build window list (Clear list)
; clear list option defines list as containing #S5
For each line in list from 1 to #LN step 1
    Load from list
    OK message {#S5=[#S5]}
End For
```