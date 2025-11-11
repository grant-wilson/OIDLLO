# Test for field enabled

Tests whether a specified field on the top window is enabled and available for user interaction.

**Platform:** All

**Parameters:** Field number (on the window)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Test for field enabled field-number
```

This command tests if the specified field on the top window has been enabled. A field is considered enabled if it is not a Display field and has not been disabled with the `Disable fields` command. The flag is always cleared if there are no windows open or if the specified field does not exist.

Square bracket notation can be used to specify the field number.

## Examples

```omnis
; example 1
Test for field enabled 4
If flag true
   Disable fields 4 to 4
Else
   OK message {Field 4 is disabled}
   Enable fields 4 to 4
End If
```

```omnis
; example 2
Test for field enabled [$cwind.$objs.CLIST.$ident]
```