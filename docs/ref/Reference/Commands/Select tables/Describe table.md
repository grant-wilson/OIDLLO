# Describe table

The `Describe table` command creates a select table which describes the columns or indexes for a specified remote database table and provides a standard way of getting information about a table.

**Platform:** All

**Parameters:**
- `Columns` or `Indexes` option
- Table name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Describe table (Columns|Indexes) {table-name}
```

## Columns Option

When the `Columns` option is specified, the `Describe table` command creates a select table with one row for each column of the specified remote database table. The information about the columns of a remote database table is listed as follows:

| Column | Description |
|--------|-------------|
| Col 1 | Column name |
| Col 2 | Omnis data type for each column |
| Col 3 | Column length (for Character columns) |
| Col 4 | Number of decimal places (for numeric columns), empty for floating point numbers |
| Col 5 | NULL or NOTNULL; where available |
| Col 6 | Empty; reserved for index info |
| Col 7 | Description for the column; where available |

The information is obtained by issuing a query to the server data dictionary and then converting the base data types to the Omnis equivalent.

**Example:**
```omnis
Format variable CLIST (List)
Set current list CLIST
Format variable COL1 (Character 10000000)
Format variable COL2 (Character 10000000)
Format variable COL3 (Character 10000000)
Define list {COL1,COL2,COL3}
Describe table (Columns)
Build list from select table
OK message {There are [#LN] columns}
```

## Indexes Option

When the `Indexes` option is specified, the `Describe table` command creates a select table which lists the unique indexes for the specified remote database table.

| Column | Description |
|--------|-------------|
| Column 1 | Unique indexed column name |
| Column 2 | Name of the index used for the column (in column 1 of the list) |
| Column 3 | Numeric position of the column within a composite index (defaults to 1 for non-composite indexes) |

You can obtain a list of non-unique indexes by adding the `/N` switch to the command, for example:

```omnis
Describe table (Indexes) {MyTable/N}
```

By adding the `/A` switch, you obtain a list of all indexes. The default switch `/U` lists the unique indexes, and can be left in or out of the command. This command allows you to write general purpose data handling procedures.

**Example:**
```omnis
Parameter TABLE (Character 10000000)
; Call me with the name of the table
; to delete the current row
Set current list KEY_LIST
Define list {KEY_NAME}
Describe table (Indexes) {[TABLE]}
Build list from select table
Begin SQL script
SQL: Delete from CUSTOMERS where
SQL: wherenames(^KEY_LIST)
End SQL script
Execute SQL script
If flag false
   OK message {can't delete row for [TABLE]}
Else
   OK message {Row deleted}
End If
; Assumes that you have set up a specification
; for the record to delete in the Omnis field
```

**See also:** `Build list from select table` and `Describe results` (which automatically builds a list of column definitions).