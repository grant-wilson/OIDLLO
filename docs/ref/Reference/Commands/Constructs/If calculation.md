# If calculation

This command tests the result of a calculation and branches if zero.

**Platform:** All

**Parameters:** Calculation

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
If calculation
```

## Description

If the result of the calculation is non-zero, the result of the test will be true; a result of zero is interpreted as false. As with all `If` commands, control passes to the following command in the procedure if the result is true; otherwise, control branches to the next `End If`, `Else`, or `Else If` in the procedure.

## Examples

```omnis
; This procedure is for a data entry window field
If CODE=0&#AFTER
   Sound bell
   ; Remain on current field
End If
```