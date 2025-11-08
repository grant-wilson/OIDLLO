Case

Platform:
Parameters:
Syntax:

All

Reversible:

NO
Constant, field name or calculation(s)

Flag affected:

NO

Case expression

The Case statement is part of a Switch construct used to choose one of an alternative set of options. The
options in a Switch construct are defined by the subsequent Case commands. The Case command takes
either a constant, field name, single calculation, or a comma-separated series of calculations. String literals
must be enclosed in quotes. Date values must match the date format in #FDT. Multi-value Case statements
are possible.

Calculate %%X as FIRSTNAME
Switch %%X
; initial expression, evaluated only once

Case 'Fred'

; if 'Fred' - do Fred's procedure, else

Case 'Jim'

; if 'Jim' - do Jim's stuff, else

Default

; expression evaluates to neither of above -
; do default thing, e.g. do Firstname's procedure

End Switch
Switch #S1
Case 'A'

OK message {Value is A}

Case 'B','C','D'

OK message {Value is B,C or D}

Default

OK message {Another value}

End Switch

