# Close check data log

Closes the check data log if it is currently open.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Close check data log
```

## Description

This command closes the check data log if it is open. The command is not reversible and the flag is not affected.

## Examples

```omnis
; procedure 10
Check data (Check records) {MYDATA.ACCOUNT}
If flag true
   Yes/No message {View log?}
   If flag true
      Open check data log (Do not wait for user)
   End If
   ; leaves log window open
Else
   OK message {The check data file command could not be carried out, please make sure that only one user is logged onto the data file}
End If

; procedure 11
Close check data log
```