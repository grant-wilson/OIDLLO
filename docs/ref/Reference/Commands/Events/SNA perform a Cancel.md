# SNA perform a Cancel

This command performs a Cancel in enter data mode and is equivalent to the user clicking on a Cancel pushbutton.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
SNA perform a Cancel
```

## Description

The `SNA perform a Cancel` command cancels the current enter data mode operation. It has the same effect as when a user clicks a Cancel pushbutton in the interface.

## Examples

```omnis
If #CLOSE&#EDATA
  OK message {Can't close in Enter data mode}
  ; Do a cancel and leave window open
  SNA perform a Cancel
  Quit to enter data
End If
```