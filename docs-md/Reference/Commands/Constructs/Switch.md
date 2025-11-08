Switch

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Expression or calculation

Switch expression

This command initiates a Switch statement. A Switch statement is a procedure construct which is used to
select a course of action from a set of options based on the value of a variable, an expression or a
calculation. It is similar to an If–Else If construct although the performance of a Switch construct tends to
be faster.

The first line of the construction contains the Switch command. This defines the variable, expression or
calculation on which the choice of action will depend. Following the Switch command, the Case commands
provide values which, if matched with the expression supplied in the Switch line, cause the procedures
between case lines to be executed.
Switch #1

; initial expression, evaluated only once

Case 100

OK message {value is 100}
; Do something for value equal to 100

Case 200

OK message {value is 200}
; Do something for value equal to 200

Default

OK message {value is neither 100 nor 200}
; do default thing

End Switch

See also Case, Default, End Switch, Break to end of switch.

