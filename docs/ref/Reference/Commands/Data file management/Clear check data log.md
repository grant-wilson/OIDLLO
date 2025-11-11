# Clear check data log

This command clears the check data log, which stores all the results of a check data operation.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Clear check data log
```

## Description

The `Clear check data log` command clears the check data log without requiring the log to be open. This allows you to remove stored check data results at any point in your code.

## Examples

```omnis
Check data (Check records) {MYDATA.ACCOUNT}
If flag true
   Yes/No message {View log}
   If flag true
      Open check data log
      ; After looking at the data log
      Yes/No message {Clear the log?}
      If flag true
         Clear check data log
      End If
   End If
Else
   OK message {The check data file command could not be carried out, ensure that only one user is logged onto the data file}
End If
```