Print format

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Format name
Print format format-name

This command prints the field list and procedures of the specified format; procedures are available for
windows and menus only. It equivalent to the Print button in the Library File Tools dialog, selected from
the Utilities menu.
; use notation to build list of formats
Local variable FLIST (List)
Set current list FLIST
Calculate FLIST as $root.lib1.$formats.$makelist($ref.name)
Redefine list {#S5}
For each line in list

Print format {[lst(#S5)]}

End for

