# Declare Cursor, Map Fields to Host, and Fetch Next Row

The **Open cursor**, **Map fields to host**, and **Fetch next row** commands let you map each row in the select table into Omnis data on a row-by-row basis.

## Cursor Commands

The `Declare cursor` command defines a SQL cursor, a named pointer to a row in the select table, and associates a SQL select statement with the cursor. The `Open cursor` command opens the cursor, parses the SQL statement, binds input data, and executes the SQL statement. The `Set current cursor` command switches Omnis to use the named cursor. The `Prepare current cursor` command opens the current cursor and parses the SQL statement but does not bind data nor execute the statement. You can later execute the statement with `Open cursor`, which you can call multiple times with some time savings over not having prepared the cursor with `Prepare current cursor`.

> **Note:** Not all servers or DAMs use SQL cursors. This means you can have only one SQL statement active at a time in a session. The following cursor command discussion applies only to those DAMs that have cursor operations.

When you execute a SQL `SELECT` statement, the current cursor points to the first row in the resulting select table. When you `Fetch next row`, you fetch the row pointed to by the current cursor and move the cursor to the next row. You can have more than one cursor active at a time, letting you select rows based on values retrieved from a completely separate select table. You use the `Set current cursor` command to use a particular cursor as the current cursor with the Fetch commands.

> **Note:** Unless you are using multiple cursors, you don't need to explicitly open a cursor; Omnis automatically opens a cursor for you.

## Map Fields to Host

The `Map fields to host` command maps a list of Omnis field names to columns of the select table. The `Fetch next row` command then loads the column values for a single row of the select table into the Omnis fields, converting the SQL data into Omnis data.

Although the easiest way to map fields is to create a file format with the structure of the columns coming back from the server, you can actually map the output row into virtually any set of fields or variables in Omnis, including hash variables, window fields, local variables, or lists. You will find that creating a file format helps keep you straight on the relationships between your application data and your server data; it also provides a useful framework for designing your user views and understanding how your application uses data.

### Map Fields to Host Syntax

The parameter list for the `Map fields to host` command may take on several different forms.

```omnis
Map fields to host { file_format }
```

where `file_format` is the name of a file format, maps all the fields in the file format to the select table. You cannot use commas (","), ellipsis dots (".."), or right angle brackets (">") in the file format name.

```omnis
Map fields to host { field1,field2,field3 }
```

maps a sequence of fields or variables of any description.

```omnis
Map fields to host { field1..field2 }
```

maps a sequence of fields in a single file format; you use the file format qualifier to include the file format name as a part of the field name.

```omnis
Map fields to host { field1.. }
```

maps `field1` and all the following fields in the file format identified as above.

```omnis
Map fields to host { ^field_items,- ^ex_field_items}
```

where `field_items` and `ex_field_items` are lists of fields, maps all the fields in the first column of the first list excluding those fields preceded by a minus. Notice the caret ("^") prefixing the list names; this notation indicates to the `Map fields to host` command to take the field names from a list.

You can also use a file format to supply field names. For example, to map all fields in `FCLIENTS` except the `PCODE` field, you use:

```omnis
Map fields to host { FCLIENT,- PCODE }
```

You can combine these field specifications in any number of ways; for example:

```omnis
Map fields to host {field1, field2..field3,file1, field4}
```

maps `field1`, the two fields `field2` and `field3` from a file format, all the columns from the file format identified by `file1`, and some field `field4`.

> **Note:** Each `Map fields to host` command resets the data mapping for the current session unless you check the **Add to mapped fields** check box.

> **Warning:** If the list of fields does not match the columns in the select table, Omnis tries to map the data as best it can. If there are more columns than fields, then Omnis doesn't copy the extra column values into Omnis variables. On the other hand, if there are more fields than columns, then Omnis leaves the extra field values unchanged. It is a good idea to match your columns and fields using a file format; otherwise, the mapping gets very confusing.

## Fetch Commands

The usual retrieval process is to fetch the rows in a loop, one at a time, until there are no more rows in the select table. To do this, you use the `Fetch next row` command, which fetches the row pointed to by the current cursor, then moves the cursor to the next row. After successfully fetching a row, the flag is true. After you fetch the last row, the next fetch returns a false flag and does nothing to the mapped fields. You then can use the `Close cursor` command to close a cursor explicitly, freeing the memory it uses.

> **Warning:** Using the `Repeat` and `Until` commands with the flag lets you fetch until the flag turns false, though you must save the value of the flag in a separate variable for the test, since other commands may reset the flag before reaching the end of the loop. You can also use a `While` command, fetching the first row before entering the loop. See the section on loops in Omnis Programming—Commands for more information.

### Scrollable Cursor Variations

There are several variations on the `Fetch next row` command that implement scrollable cursors:

- `Fetch previous row` fetches the row before the current row
- `Fetch first row` fetches the first row in the select table and points the cursor at the second row
- `Fetch last row` fetches the last row in the select table and points the cursor off the end of the select table
- `Fetch current row` fetches the current row and leaves the cursor pointing to that row
- `Fetch next row` fetches the current row and points the cursor to the row after the current row

> **Note:** Most DAMs do not yet support scrollable cursors. See the Troubleshooting section below for notes on what commands each DAM does not support.

## Example

The following procedure selects the `NAME` and `NUMBER` columns from a server table `Contacts` and fetches the rows one at a time, processing each row as it fetches it. `FCONTACTS` is an Omnis file format defined with the `NAME` and `NUMBER` fields.

```omnis
Map fields to host { FCONTACTS}
Perform SQL { SELECT selectnames(FCONTACTS) FROM Contacts }
Call procedure SQL/99 { Error trap }
; Creates the select table
Repeat
    Fetch next row
    ; Process the row
Until flag false
```