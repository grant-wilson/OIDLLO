# Build field names list

This command builds a list containing the name of each field in the specified file format. The list is built in the current list for which the columns must have been defined.

**Platform:** All

**Parameters:**
- `Clear list` - Clears the current list and redefines it to include only the `#S5` field
- `Full names` - Creates a list in which the fields are prefixed with the file format name (e.g., `PO_DATE` becomes `FPORDERS.PO_DATE`)
- `file-name` - The file format from which to build the field names list

**Reversible:** YES (when the `Clear list` option is used)

**Flag affected:** YES (cleared if the value of `#LM` prevents a complete list from being built)

**Syntax:**

```omnis
Build field names list [([Clear list][,Full names])] {file-name}
```

The command builds a list with the following column structure:

**Column 1:** Field name (only Column 1 when the `Clear list` option is used)

**Column 2:** Field type and length

**Column 3:** Description (for index fields only)

The `Full names` option creates a list in which the fields are prefixed with the file format name. For example, `PO_DATE` becomes `FPORDERS.PO_DATE`. 

The `Clear list` option clears the current list and redefines it to include only the `#S5` field. With this option, the command becomes reversible, meaning the original contents of the list are restored. The flag is cleared if the value of `#LM` prevents a complete list from being built.

**Example:**

```omnis
Set current list #L2
Build field names list (Clear list){F1}
; defines the list as containing #S5
For each line in list from 1 to #LN step 1
   OK message {#S5=[lst(#S5)]}
End For
```