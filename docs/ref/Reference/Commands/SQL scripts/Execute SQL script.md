# Execute SQL script

Executes the contents of the SQL buffer containing SQL statements or transactions specified between `Begin SQL script` and `End SQL script` commands.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Execute SQL script
```

## Description

This command executes the contents of the SQL buffer, that is, the SQL statement or transaction contained within the previously specified `Begin SQL script` and `End SQL script` commands.

After the evaluation of the square bracket notation and indirect square bracket notation, the contents of the SQL buffer is sent to the remote database as a series of SQL statements.

Syntax errors in commands generate errors and return a false flag. Non-fatal errors during a command do not prevent further commands from executing. This means that it is important to test the flag after an `Execute SQL script`. The function `sys(131)` returns the error code reported by the server and `sys(132)` returns the error text supplied by the server.

The default action for a session is to commit all uncommitted statements after a successful `Execute SQL script` and to rollback all uncommitted statements after an unsuccessful `Execute SQL script` at the next `Begin SQL script`, `Reset cursor(s)` or `Logoff from host`. The `Autocommit (Off)` command allows the automatic commit and rollback to be disabled so that you can use `Commit current session` and `Rollback current session` commands to control transaction management.

The commands `Begin SQL script`, `Execute SQL script`, `Perform SQL`, and `Reset cursor(s)` all empty the SQL statement buffer for the current session.

## Examples

```omnis
Begin SQL script
SQL: Create table TABLE1 createnames(file1)
End SQL script
Execute SQL script
If flag false
   OK Message {Create failed: [sys(132)]}
   Reset cursor(s)
   Quit all procedures
End If
```