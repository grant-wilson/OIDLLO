# SNA perform an OK

This command terminates enter data mode by performing an OK.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
SNA perform an OK
```

## Description

If you execute this command, then issue a `Close top window` command, the window control procedure detects the `#OK` event.

## Examples

In the following example, the window control procedure detects the user tabbing out of field 8 and performs an OK:

```omnis
If #AFTER & #EF=8
   Yes/No message {Save now?}
   If flag true
      SNA perform an OK
      Quit to enter data
   End If
End If
```