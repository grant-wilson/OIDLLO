# End SQL script

This command defines the end of a block of SQL statements and text which are placed in the SQL buffer before being sent with the `Execute SQL script` command.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
End SQL script
```

## Description

The `End SQL script` command marks the end of a block of SQL statements that was started with the `Begin SQL script` command. All SQL statements and text between these commands are placed in the SQL buffer before being sent to the database server with the `Execute SQL script` command.

When Autocommit is enabled, the statements between the `Begin SQL script` and `End SQL script` commands are committed or rolled back automatically.

The `Perform SQL` command is an alternative to the Begin-End-Execute SQL script sequence, and allows SQL statements to be executed while bypassing the SQL buffer.

## Examples

```omnis
Begin SQL script
Describe table (Columns)
Build list from select table
SQL: Insert table_name Col1, Col2 values
SQL: ([lst(1,Col1)], [lst(1,Col2)])
End SQL script
Execute SQL script
; If flag is returned true, no errors and the
; transaction is committed at the next Begin SQL script
```

## See also

- `Begin SQL script`
- `Execute SQL script`
- `Perform SQL`