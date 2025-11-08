Until calculation

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Calculation

Until calculation

This command terminates a Repeat–Until conditional loop specifying a calculation as the condition. The
calculation is evaluated at the end of the loop and which continues if the derived value is zero.
; This procedure prints 10 messages
Calculate #1 as 1
Repeat

OK message {Loop number [#1]}
Calculate #1 as #1+1

Until #1>=11
; Loop ends when #1 >= 11

See also Until flag false, Until flag true.

