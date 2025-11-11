# Perform SQL

Sends a SQL statement directly to the current session without loading the SQL buffer.

**Platform:** All

**Parameters:** SQL script

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Perform SQL {sql-script}
```

## Description

This command sends a SQL statement directly to the current session without loading the SQL buffer. It replaces the following sequence:

```omnis
Begin SQL script
SQL: <sql-script>
End SQL script
Execute SQL script
```

The flag is set if the server accepts the SQL statement. Otherwise, the functions `sys(131)` and `sys(132)` can be used to report the error returned from the server.

## Examples

```omnis
Set current session {Session_Ora}
Reset cursor(s) (Current)
Perform SQL {Select Name from Clients where Name like J%}
If flag false
    OK message {Error returned: [sys(132)]}
End If
```