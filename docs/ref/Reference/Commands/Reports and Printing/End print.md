# End print

Terminates the current report and prints the totals section.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
End print
```

This command terminates the current report and prints the totals section. Running totals of fields in the Record section can be printed by including the same fields in the Totals section of the report. Provided the Totaled attribute is chosen for the field in the Record section, Omnis automatically maintains a running total.

`End print` cancels the Prepare for print mode and must be included after a `Prepare for print` command even if a totals section is not required.

The flag is cleared if there is no report in progress.

## Examples

```omnis
Set main file {f_client}
Set report name r_letters
Send to screen
Prepare for print
Repeat
    Print record
    Next
Until flag false
End print
```