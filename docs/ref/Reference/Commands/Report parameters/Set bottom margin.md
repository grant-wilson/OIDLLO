# Set bottom margin

This command specifies the bottom margin for the current report format.

**Platform:** All

**Parameters:**
- Measurement in cms - When checked, the measurement value is interpreted as centimeters; when unchecked, the value is interpreted as inches

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Set bottom margin [(Measurement in cms)] {number}
```

This command overrides the bottom margin setting in the report parameters dialog until the current report is reset. The margin setting applies to the current report format and persists until a new report name is set or the report is reset.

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
Set report name RTOTALS
; The settings for Rorders are now wiped out
```