# Status and Error Functions

The `sys()` function returns error and status information from the current session. The most important functions are `sys(131)` and `sys(132)`, which return server errors.

## System Functions Reference

| Function | Returns |
|----------|---------|
| `sys(130)` | The name and version of the DAM; empty if you have not issued the Start session command |
| `sys(131)` | The error code of the last command sent to the server, zero for no error; codes are specific to the server DBMS, see the DBMS documentation |
| `sys(132)` | The error text that corresponds to the error code |
| `sys(133)` | The number of columns for the current select table |
| `sys(134)` | The number of rows processed by the previous SQL statement; set after INSERT, UPDATE, and DELETE statements, zero after most other statements |
| `sys(135)` | The number of rows you have fetched from the select table; after selecting all rows with Retrieve rows to file, Build list from select table, or the final Fetch next row, corresponds to the number of rows in the select table |
| `sys(136)` | Name of the current cursor |
| `sys(137)` | Name of the current session |
| `sys(138)` | 1 if there are more rows to fetch, 0 if there are none; this helps deal with multiple select tables in SQL Server |

## Error Handling

All server errors set the flag to false. If you get errors during an Omnis command and the error is not a fatal Omnis error, it does not prevent execution of further commands. You should always test the flag after SQL commands and take the appropriate action.

### Example

```omnis
Set session { CHAN_TUT }

Start session { ORACLE }

If flag false

OK Message { Start failed }

Reset cursor (Session)

Quit all procedures

End If

Set username { your_name }

Set password { your_password }

Logon to host

If flag false

OK Message { Logon failed: [sys(131)]--[sys(132)] }

Reset cursor (Session)

Quit all procedures

End If
```