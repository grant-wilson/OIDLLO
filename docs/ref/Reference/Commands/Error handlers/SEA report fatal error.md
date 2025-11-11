# SEA report fatal error

This command causes the default action for a fatal error to occur. If the debugger is available, it is invoked. Otherwise, execution halts with an error message.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
SEA report fatal error
```

## Description

SEA stands for Set Error Action. This command, like the other SEA commands, should only be used from within an error handler. The SEA commands determine the behavior following fatal or warning errors.

This command forces the default fatal error action to occur, which can be useful when you want to escalate a warning error to a fatal error within your error handling logic.

See `Load error handler` for more information on error handling.

## Examples

```omnis
; This causes a warning error to generate
; the same action as a fatal error
If #ERRCODE=KerrUnqindex
  ; KerrUnqindex is a warning error code
  SEA report fatal error
  ; Replace with your own procedure for final version
End If
```