# Build list from select table

Copies the select table for a cursor into an Omnis list, with each row in the select table corresponding to one line in the list.

**Platform:** All

**Parameters:**
- List name (default is the current list)
- Cursor name (default is the current cursor)
- Add CRB fields (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Build list [list-name] from select table [for cursor cursor-name] [(Add CRB fields)]
```

This command copies the select table for the current or specified cursor into the current or specified list. Each row in the select table corresponds to one line in the Omnis list. A `Define list` command should have already been executed to ensure that suitable list field types correspond to the correct table columns.

`Build list from select table` appends lines to the current or specified list. Since this command does not clear the list, it may be necessary to clear the list first. `#LM` can be used to limit the size of the resulting list. The flag is cleared after all rows have been fetched and added to the list.

A `Build list from select table` occurring after a sequence of `Fetch next row` commands only stores the part of the table which has not already been fetched.

**Note:** Picture and Binary field types are not supported by `Build list from select table`.

The `Add CRB fields` option adds values taken from the current record buffer to the list. This can be used for columns with no available SQL data and slows down the command by about 20%.

## Examples

Basic usage:

```omnis
Format variable FLIST (List)
Set current list FLIST
Define list (COL1,COL2,COL3,COL4)
Describe database (Tables)
Build list from select table
```

For potentially large tables, setting the maximum number of lines in the list allows users to control the retrieval of the rows:

```omnis
Calculate #LM as 0
Repeat
    Calculate #LM as 50 + #LM
    Build list from select table
    If flag true
        Yes/No message {Load next 50?}
    End If
Until flag false
```

## See also

`Set current list`, `Define list`