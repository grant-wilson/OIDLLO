# DBMS Independence through Name Functions

Several functions are available for use between `Begin SQL script` and `End SQL script` to create parts of SQL statements. Each of these functions takes a file name or field name list as a parameter and evaluates to a string of text that Omnis inserts automatically into the SQL buffer. With these functions, you can write general-purpose procedures that work with any server without typing long SQL statements. They are of greatest benefit when you have Omnis file formats that map directly to the tables or views on the server.

## Example

You can call the following procedure with the name of an Omnis file format, a SQL table name, and the name of the unique key column for the table. It then updates the row on the server with the values in the Omnis CRB.

```omnis
Parameter PFile (Character 10000000)
Parameter PTable (Character 10000000)
Parameter PKey (Character 10000000)

Begin SQL script
SQL: UPDATE [PTable] updatenames([PFile]) WHERE wherenames([PKey])
End SQL script

Execute SQL script

If flag false
   OK message {Error [sys(131)] when executing Update}
Else
   OK message {Updated record for [PKey] OK}
End If
```

## Parameter Format

The "file name or field name list" parameter in all the functions has the same format as that for the `Map fields to host` command (see below).

## Qualified Column Names

All of the functions except `createnames()` let you append the optional flag `/Q` to file format and field names. This option tells Omnis to use fully qualified column names, prefixing the column names in the SQL statement with the table name (derived from the file format name).