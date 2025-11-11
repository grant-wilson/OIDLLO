# Rollback current session

Cancels all transactions for the current session, causing any SQL transactions sent to the server since the last commit to be rolled back.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Rollback current session
```

## Description

This command cancels all transactions for the current session. It causes any SQL transactions sent to the server since the last commit to be rolled back. 

The `Rollback current session` command is usually used in conjunction with `Autocommit (Off)`, and allows finer control of transaction management than the default Autocommit system. With `Autocommit (On)`, the default action for a session is only to rollback all unsuccessful statements after an unsuccessful `Execute SQL script`.

A standard transaction management strategy is:

```omnis
Autocommit (Off)
Begin SQL script
; SQL transaction
End SQL script
Execute SQL script
If flag false
   Rollback current session
Else
   Commit current session
End If
```

Note that `Commit current session` and `Rollback current session` override `Autocommit (On)`.