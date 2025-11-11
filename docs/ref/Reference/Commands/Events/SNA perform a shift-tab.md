# SNA perform a shift-tab

This command moves the cursor to the preceding field.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
SNA perform a shift-tab
```

This command moves the cursor to the preceding field, effectively performing the same action as if the user had pressed Shift+Tab on the keyboard.

## Examples

A typical window procedure might be:

```omnis
If #AFTER & not(#CANCEL)
  If (CODE >100)&(VALUE<30)
    SNA perform a shift-tab
    Quit to enter data
  End If
End If
```