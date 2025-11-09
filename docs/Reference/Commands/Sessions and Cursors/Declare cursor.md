# Declare cursor

Defines a cursor for the current session and associates it with a SQL statement.

**Platform:** All

**Parameters:**
- Cursor name â€” The name for the cursor
- SQL script â€” The SQL statement to be executed

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Declare cursor cursor-name for sql-script
```

This command defines a cursor for the current session and allows you to send a SQL statement. The `Declare cursor` command takes a new cursor name and a SQL script for that cursor to be executed for the current session. This command opens a session for the named cursor if one does not exist.

This command is equivalent to:

```omnis
Set current cursor
Begin SQL script
SQL:
End SQL script
```