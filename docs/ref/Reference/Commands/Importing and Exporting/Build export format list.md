# Build export format list

Builds a list containing the name of each available export format.

**Platform:** All

**Parameters:** 
- `Clear list` (optional) - Clears the current list and redefines it to include only the #S4 field

**Reversible:** YES (when Clear list option is used)

**Flag affected:** YES (cleared if #LM prevents a complete list from being built)

**Syntax:**
```omnis
Build export format list [(Clear list)]
```

This command builds a list containing the name of each export format. The list is built in the current list for which the single column must have been defined.

The list contains the following column:

- **Column 1:** Export format name

The `Clear list` option clears the current list and redefines it to include only the #S4 field. With this option, the command becomes reversible. The flag is cleared if the value of #LM prevents a complete list from being built.

## Examples

This example displays the names of the export file formats:

```omnis
Set current list #L2
Build export format list (Clear list)
; Defines the list as containing #S4
Calculate #L as 1
Load from list
Repeat
  OK message {#S4=[#S4]}
  Calculate #L as #L+1
  Load from list
Until #L>#LN
```