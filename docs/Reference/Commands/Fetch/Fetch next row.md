# Fetch next row

The `Fetch next row` command fetches or reads the next row of the select table. A series of `Fetch next row` commands enables the select table to be processed on a row-by-row basis in descending order.

**Platform:** All

**Parameters:**
- Cursor name (Current is the default)
- List of files and/or fields

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Fetch next row [from cursor-name] [into {file|field1[,file|field2]...}]
```

## Description

The flag is set if a row is fetched. If a list of fields is added to the `Fetch` command, the current map is overwritten and the columns are mapped into the fields listed.

If a field list is not specified, the `Map fields to host` command can be used to map a list of Omnis field names, one for each column of the select table. The `Fetch next row` command is used to load the column values for a single row of the select table into the defined Omnis fields. The ordering of the fields in the `Map fields to host` statement and the order of the columns in the select table determine how the columns are read into the fields. The first column maps to the first defined field, and so on.

The previous, first, last, or current row can be fetched using one of the other `Fetch...` commands. Their behavior is the same as `Fetch next row` except that they fetch a different row.

## Examples

The following example prints an Omnis report using data from the select table:

```omnis
Set report name R_SQL1
Map fields to host {File1}
Prepare for print
Fetch next row
While flag true
  Print record
  Fetch next row
End While
; Last fetch found empty table
End print
```

The following example prints an Omnis report using data from the select table:

```omnis
Set report name REL
Begin SQL script
  SQL: Select * from FELEMENTS WHERE ATNO < '50';
End SQL script
Execute SQL script
If flag false
  OK message {Select error//[sys(132)]}
  Reset cursor(s) (Current)
  Quit all procedures
End If
Map fields to host {FELEMENTS}
Fetch next row
; Gets the first row of the select table
If flag true
  Prepare for print
  Repeat
    Print record
    Fetch next row
  Until flag false  ;; this indicates end of select table
  End print
Else
  OK message {No rows were selected to print}
End If
```

## See also

`Map fields to host`