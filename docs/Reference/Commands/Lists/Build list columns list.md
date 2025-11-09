# Build list columns list

This command builds a list containing the column definitions of a specified list, allowing you to design general purpose list handling procedures. The names and column data types are compiled into the current list.

**Platform:** All

**Parameters:**
- List name or number (default is the current list)
- Clear list (optional)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Build list columns list [list-name] [(Clear list)]
```

The column names and data types are compiled into the current list. The current list column headings are ignored, but to obtain all the available information, the list can be defined with two columns (character fields). If the current list contains only one column, the field names alone are compiled and placed in the first column.

The `Clear list` option clears and defines the current list to contain one column, `#S5`. If the command is in a reversible block, the list contents are returned to their former values when the procedure terminates.

The flag is cleared if the value of `#LM` prevents a complete list from being built.

## Examples

The following procedure and the resulting list data illustrate the typical values produced:

```omnis
Set current list #L8
Define list {PO_DATE, PO_NUMBER, PO_BATCHED, SU_CONTACT, IT_UNITPRICE}
Set current list #L1
Define list {#S2,#S3}
Build list columns list #L8
```

The values loaded into `#L1`:

| #S2 | #S3 |
|-----|-----|
| PO_DATE | Short date 2000..2099 |
| PO_NUMBER | Character 15 |
| PO_BATCHED | Boolean |
| SU_CONTACT | Character 30 |
| IT_UNITPRICE | Number 2 dp |

To view these results, execute the procedure and then right-click (or Option-click on macOS) on each list name to display the Field popup menu. The first option in the menu displays the values in the list.