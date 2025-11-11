# Set label width

Sets the width of labels when printing label reports.

**Platform:** All

**Parameters:** Measurement (optional), number

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Set label width [(Measurement in cms)] {number}
```

This command specifies the width of the labels when printing labels. It overrides the value set in the report parameters dialog until the current report is next reset. The width should be measured from the edge of one label to the corresponding edge of the next.

The record section marker attributes are used to set up the vertical spacing between labels and can be adjusted from procedures with the `Set record spacing` command.

## Examples

```omnis
Set report name RLABELS
Set labels across page {4}
Set record spacing {3}
Set repeat factor {2}
; Two of each label
Set label width (Measurement in cms) {4.5}
; Default measurement is inches
Print report
```