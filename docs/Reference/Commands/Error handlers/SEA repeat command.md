# SEA repeat command

Attempts to repeat the command that caused an error within an error handler. SEA stands for Set Error Action.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
SEA repeat command
```

This command attempts to repeat the command that caused an error. It is most useful after an out-of-memory condition and is always used within an error handler.

It is your responsibility to ensure that an endless looping situation between the error handler and the command is not created. You must also ensure that any side effects of the original execution of the command which caused the error are taken into account.

## Example

```omnis
; error handler traps attempt to edit locked
; record and the user presses break key
If #ERRCODE=kerrCantlock
   Yes/No message {Cancel edit}
   If flag true
      Quit all procedures
   Else
      SEA repeat command
   End If
End If
```

## See also

Load error handler