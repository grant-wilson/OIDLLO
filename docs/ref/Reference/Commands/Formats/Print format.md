# Print format

Prints the field list and procedures of a specified format to the default printer or output destination.

**Platform:** All

**Parameters:** Format name

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Print format format-name
```

This command prints the field list and procedures of the specified format. Procedures are available for windows and menus only. It is equivalent to using the Print button in the Library File Tools dialog, which can be accessed from the Utilities menu.

## Examples

```omnis
; use notation to build list of formats
Local variable FLIST (List)
Set current list FLIST
Calculate FLIST as $root.lib1.$formats.$makelist($ref.name)
Redefine list {#S5}
For each line in list
  Print format {[lst(#S5)]}
End for
```