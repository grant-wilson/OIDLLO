# SNA perform a tab

Moves the cursor to the next field in the window.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
SNA perform a tab
```

This command moves the cursor to the next field. A window control procedure can be set up to trap OK events and convert them into Tab events.

## Examples

```omnis
If #OK & not(#EF=8)
  SNA perform a tab
  Quit to enter data
End If
```