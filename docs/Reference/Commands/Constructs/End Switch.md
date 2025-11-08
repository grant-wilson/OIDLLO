End Switch

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

End Switch

This command terminates a Switch statement and defines the point where procedure execution continues
after each Case statement.
Switch X

; initial expression, evaluated only ONCE

Case 1

; expression evaluates to 1, i.e. X=1
; do something, jump to End switch

Case 4

; expression evaluates to 4, i.e. X=4
; do something different, jump to End switch

Default

; expression evaluates to neither of above -
; do default thing

End Switch

See Switch, Case, Default.

