# SQL

This command adds a line of script to the SQL buffer, loading it with text ready to be sent to the remote database by the subsequent `Execute SQL script` command.

**Platform:** All

**Parameters:** sql-script (text field)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
SQL: sql-script
```

## Description

The `SQL:` command loads the SQL script buffer with lines of text. The `Begin SQL script` and `Reset cursor(s)` commands clear the buffer ready for a new script. The parameter is a text field which can contain square bracket and indirect square bracket notation, which is used to send data to the server as a "bind" variable.

Each `SQL:` line is added to the current buffer with a carriage return delimiter. When the script is sent to the server, each carriage return is replaced by a space character. A SQL statement can be split over more than one line, but literal values must not be split between lines. A line can contain more than one SQL statement provided that the appropriate delimiter is used.

Text loaded into the buffer must be valid SQL script and must be understood by the server. Square brackets are used to load the buffer with text obtained from Omnis functions, variables, and calculations. Indirect notation of the form `@[Field]` is not evaluated in Omnis but is handled by the DA Modules, and allows field values to be passed to the server without the need for them to be included in the text of a SQL statement.

## Examples

```omnis
Set current session {SY_ONE}
Begin SQL script
SQL: Insert into [TABLE]
SQL: (col1,col2)
SQL: VALUES (@[FIELD1],@[FIELD2])
End SQL script
Execute SQL script
; Deal with errors now
```