# Commit current session

Commits any changes made to server tables following an Execute SQL script, issuing an explicit instruction to make permanent any changes made to the server.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Commit current session
```

This command allows finer control of transaction management than the default Autocommit action. With Autocommit (On), Omnis will commit all uncommitted statements after a successful Execute SQL script at the next `Begin SQL script`, `Logoff from host`, or `Reset session`, and rollback all unsuccessful statements after an unsuccessful Execute SQL script.

The `Commit current session` command can only be used when Autocommit is off.

```omnis
Autocommit (Off)   ;; must be off for Commit to work
Begin SQL script
SQL: Delete Elements where ATNO>50
End SQL script
Execute SQL script
If flag true
   Commit current session
Else
   Rollback current session
End If
```

Autocommit waits for the next `Begin SQL script` before committing. Some servers close cursors on committing and dispose of the select table. By waiting for the next `Begin SQL script`, you get a chance to process the select tables.