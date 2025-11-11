# Set record spacing

Sets the line spacing for the record section of a report format.

**Platform:** All

**Parameters:**
- Measurement (number) - The spacing measurement value
- Measurement in cms (checkbox) - When checked, measurement is in centimeters; when unchecked, measurement is in inches

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Set record spacing [(Measurement in cms)] {number}
```

This command specifies the line spacing for the record section of the current report format. It overrides the setting in the record section attributes for the current report. The setting remains in force until the next `Set report name` command.

The measurement can be specified in either inches (default) or centimeters. Use the `(Measurement in cms)` notation to specify centimeters.

## Examples

```omnis
Set report name RLABELS
Set labels across page {3}
Set record spacing (Measurement in cms) {5.2}
Print report
; Default measurement is inches
```