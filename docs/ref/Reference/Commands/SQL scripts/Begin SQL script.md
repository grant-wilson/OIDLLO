# Begin SQL script

This command defines the start of a block of SQL statements and text to be stored in the SQL buffer. The SQL text buffer is cleared. The `End SQL script` command defines the end of the block.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Begin SQL script
```

The lines between `Begin SQL script` and `End SQL script` are not checked by Omnis in any way and must be valid SQL script in order for the server to be able to operate on them. When an `Execute SQL script` command is issued, the text in the buffer is sent to the remote computer. The `Begin SQL script` and `End SQL script` markers usually denote a transaction which Omnis will automatically commit if no errors occur.

The commands `Begin SQL script`, `Execute SQL script`, `Perform SQL`, and `Reset cursor(s)` all empty the SQL statement buffer for the current session.

## Examples

```omnis
; procedure to select all customers
Begin SQL script
SQL: Select * from CUSTOMERS
End SQL script
Execute SQL script
```