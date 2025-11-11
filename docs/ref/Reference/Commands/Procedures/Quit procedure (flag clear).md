# Quit procedure (flag clear)

This command quits the current procedure and clears the flag so that the calling procedure can take further action appropriate to the state of the flag. Normally a procedure ends with the state of the flag based on the last command which affected the flag.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Quit procedure (flag clear)
```

## Description

The `Quit procedure (flag clear)` command immediately exits the current procedure and sets the flag to false. This allows the calling procedure to determine the outcome and take appropriate action based on the cleared flag state. This is particularly useful when you need to explicitly signal a failure or unsuccessful operation to the calling context.

## Examples

The following example illustrates a situation where each client in a data file can be deleted only if the account balance is zero. If the procedure deletes an entry, the flag is set to true; otherwise, it is cleared by the `Quit procedure (flag clear)` command.

```omnis
If CLBALN<>0
  OK message (Sound bell) {This client cannot be deleted}
  Quit procedure (flag clear)
Else If CLBALN=0
  Working message {Deleting [NAME]'s account}
  Perform SQL {DELETE from CTABLE where C_CODE=@[C_CODE]}
  If flag true
    Quit procedure (flag set)
  End If
End If
```