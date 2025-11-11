# Close design

Closes a specified design window.

**Platform:** All

**Parameters:** Format name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Close design {format-name}
```

This command closes the specified design window. Closing a format which is not open simply clears the flag.

## Examples

```omnis
Close design {STARTUP}
; Closes design screen STARTUP but leaves format
; name in Recent Formats menu in Design menu
If flag false
   OK message {There was nothing to close!}
End If
```