# Set left margin

Sets the left margin for the current report format.

**Platform:** All

**Parameters:**
- Measurement in cms (optional) - If checked, the measurement is in centimeters; if unchecked, measurement is in inches
- number - The margin measurement value

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Set left margin [(Measurement in cms)] {number}
```

This command specifies the left margin for the current report format. It overrides the left margin setting in the report parameters dialog until the current report is reset.

## Examples

```omnis
Set report name Rorders
Yes/No message {Print on metric A4 paper?}
If flag true
    Set bottom margin (Measurement in cms) {2.34}
    Set top margin (Measurement in cms) {1.2}
    Set left margin (Measurement in cms) {1.2}
Else
    Set bottom margin {0.5}
    Set top margin {0.5}
    Set left margin {0.5}
    ; Default measurement is inches
End If
Print report
```