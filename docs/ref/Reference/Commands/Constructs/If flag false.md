# If flag false

Tests the flag and executes the subsequent commands if the flag is false. If the flag is true, control branches to the next `Else`, `Else If`, or `End If` in the procedure.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
If flag false
```

## Description

This command implements a conditional branch in a procedure based on the result of the previous command. It tests the flag and if it is false, the commands following `If flag false` are executed. However, if the flag is true, control branches to the next `Else`, `Else If`, or `End If` in the procedure.

## Examples

```omnis
Test for window open {w_calendar_date}
; If the window is closed, flag will be false
If flag false
  Set main file {f_constant}
  Clear main file
  Next
End If
```