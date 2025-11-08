Build field names list

Platform:
Parameters:

All

Reversible:

YES

Flag affected:

YES

File name
¤ Clear list
¤ Full names

Syntax:

Build field names list [([Clear list][,Full names])] {file-name}

This command builds a list containing the name of each field in the specified file format. The list is built in
the current list for which the columns must have been defined. The columns are

Column 1*
Field name

Column 2
Field type  and
length

Column 3
Description; for index
fields only

* Column 1 only when the Clear list option is used: see below

The Full names option creates a list in which the fields are prefixed with the file format name, for example,
PO_DATE becomes FPORDERS.PO_DATE. The Clear list option clears the current list and redefines it to
include only the #S5 field. With this option the command becomes reversible, that is, the original contents
of the list are restored. The flag is cleared if the value of #LM prevents a complete list from being built.
See the following example.

Set current list #L2
Build field names list (Clear list){F1}
; defines the list as containing #S5
For each line in list from 1 to #LN step 1

OK message {#S5=[lst(#S5)]}

End For

