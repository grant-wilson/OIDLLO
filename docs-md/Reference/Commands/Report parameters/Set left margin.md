Set left margin

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Measurement
¤ Measurement in cms (leave unchecked for inches)

Syntax:

Set left margin [(Measurement in cms)] {number}

This command specifies the left margin for the current report format. It overrides the left margin setting in
the report parameters dialog until such time as the current report is reset.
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

