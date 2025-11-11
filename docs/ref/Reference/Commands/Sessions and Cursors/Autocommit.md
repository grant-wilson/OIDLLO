# Autocommit

Controls the automatic commit or rollback behavior for SQL transactions in Omnis.

**Platform:** All

**Parameters:** On or Off mode (On is the default)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Autocommit (On|Off)
```

This command turns on or off the automatic commit or rollback; on is the default. It allows you to turn off the default behavior of Omnis whereby statements between `Begin SQL script` and `End SQL script` commands that are completed without error are automatically committed at the next `Begin SQL script`, `Reset session`, or `Logoff from host`. After each `Execute SQL script`, an error causes Omnis to roll back the transaction. The default for a session which has not issued an `Autocommit` command is automatic commit on. SQL statements sent to a remote database using `Perform SQL` are committed at the next `Begin SQL script`, `Reset session`, or `Logoff from host`.

When `Autocommit` is off, the `Commit current session` and `Rollback current session` commands can be used to commit or rollback uncommitted statements at any time; with automatic commit off, Omnis will only issue explicit commits and rollbacks when it encounters these commands. (Under some circumstances, the external database may commit or rollback as a consequence of some other action.) `Commit current session` and `Rollback current session` can be used with automatic commit switched on but there will not, usually, be anything to commit or rollback.

## Examples

```omnis
Autocommit (Off)
Begin SQL script
SQL: Update TABLE set (column='value')
SQL: where CODE='IDI'
End SQL script
Execute SQL script
If flag true
    Commit current session
End If
```