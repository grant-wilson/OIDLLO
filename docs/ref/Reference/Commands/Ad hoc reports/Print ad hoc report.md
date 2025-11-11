# Print ad hoc report

Opens and prints an Ad hoc report file previously saved to disk. The output is directed to the current report destination.

**Platform:** All

**Parameters:**
- `report-name` - Name or path of the ad hoc report file to print
- `Ask for job setup` - (Optional, Macintosh only) Allows printer options to be selected before sending output to the printer

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Print ad hoc report [(Ask for job setup)] {report-name}
```

This command opens and prints an Ad hoc report file previously saved to disk. The output is directed to the current report destination. The flag is set if the report is opened and printed successfully.

The `Ask for job setup` option (Macintosh only) allows the printer options to be selected before sending the output to the printer.

## Examples

```omnis
; example 1
Send to screen (Do not wait for user) {STACK}
Print ad hoc report {SalesTotals}
; Full path names can be given for example, for Mac
Print ad hoc report {HD40:Omnis:SalesTotals}
; For DOS or OS/2 machines:
Print ad hoc report {D:\Omnis\SalesTot.ahr}
If flag false
    OK message {Can't find the report file}
End If

; example 2
Calculate #S2 as 'MyAd hoc'
Test if file exists {[#S2]}
If flag true
    Print ad hoc report {[#S2]}
End If
```