# Set top margin

Sets the top margin for the current report format.

**Platform:** All

**Parameters:**
- **Measurement in cms** (optional): When checked, the measurement value is in centimeters; when unchecked, the measurement is in inches

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Set top margin [(Measurement in cms)] {number}
```

This command specifies the top margin for the current report format. It overrides the top margin setting in the report parameters dialog until such time as the current report is reset.

## Examples

```omnis
Set report name Rorders
Yes/No message {Print on metric A4 paper?}
If flag true
    Set bottom margin (Measurement in cms) {2.34}
    Set top margin (Measurement in cms) {1.2}
Else
    Set bottom margin {1.0}
    Set top margin {1.0}
    ; Default measurement is inches
End If
Print report
```