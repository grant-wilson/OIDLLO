Set record spacing

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Measurement (number)
¤ Measurement in cms (leave unchecked for inches)

Syntax:

Set record spacing [(Measurement in cms)] {number}

This command specifies the line spacing for the record section of the current report format. It overrides the
setting in the record section attributes for the current report. The setting remains in force until the next Set
report name  command.
Set report name RLABELS
Set labels across page {3}
Set record spacing (Measurement in cms) {5.2}
Print report
; Default measurement is inches

