# Reset cursor(s)

This command resets the specified cursor(s) for a server, allowing you to clear SQL buffers, error status, and select tables for one or more cursors.

**Platform:** All

**Parameters:** Current | Session | All option (Current is the default)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Reset cursor(s) (Current|Session|All)
```

## Description

This command has three possible values: `Current`, `Session`, or `All`.

The `Current` option clears or empties the SQL buffer, the error status, and select table for the current cursor.

The `Session` option resets all cursors in the session containing the current cursor.

The `All` option resets all open cursors.

## Examples

```omnis
Reset cursor(s) (Current)
Perform SQL {Select * from elements}
Build list from select table
If [#LN]>0
    OK message {[#LN] records found}
Else
    OK message {No records found}
End If
```