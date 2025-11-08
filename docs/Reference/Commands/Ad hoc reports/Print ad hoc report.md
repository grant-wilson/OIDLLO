Print ad hoc report

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Report name
¤ Ask for job setup (this parameter Macintosh only)

Syntax:

Print ad hoc report [(Ask for job setup)] {report-name}

This command opens and prints an Ad hoc report file previously saved to the disk. The output is directed to
the current report destination. The flag is set if the report is opened and printed.

The Ask for job setup option (Macintosh only) allows the printer options to be selected before sending the
output to the printer.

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

