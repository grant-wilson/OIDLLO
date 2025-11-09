# Clear window control procedure

This command clears the control procedure for the current window. Events continue to be passed to the library control procedure if one is in force.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Clear window control procedure
```

## Detailed Description

The `Clear window control procedure` command removes any previously set control procedure from the current window. When this command is executed, the window will no longer direct events to a custom control procedure. However, if a library control procedure is active, events will continue to be passed to it.

This command is typically used after you have finished processing custom window events and want to restore default event handling behavior.

## Examples

```omnis
If #CLICK
  ; Edit current row
  Set window control procedure 99
  Enter data
  If flag true
    Call procedure 50 {SQL_Update}
  End If
  Clear window control procedure
End If
```

## See also

- `Set window control procedure`