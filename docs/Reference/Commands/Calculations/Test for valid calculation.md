Test for valid calculation

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Calculation
Test for valid calculation {calculation}

This command tests a calculation before it is evaluated. It is essential to test strings to be evaluated by the
eval(), evalf() and fld() functions before allowing them to be evaluated.

The flag is set True if the calculation is valid.
Calculate #S1 as 'SALARY >= #5'
Test for valid calculation {evalf(#S1)}
If flag true

Set search as calculation {evalf(#S1)}

End If
Find first on SALARY (Use search)

See eval() and evalf() functions in chapter 1 of this manual.

