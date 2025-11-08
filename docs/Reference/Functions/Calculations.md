Calculations
eval()
evalf()
You can test calculations before Omnis evaluates them using these functions.

eval()

eval(fieldname|variable)
Evaluates a calculation held as a string in fieldname. For example, if #S1 contains the string
'3*4/2', eval(#S1) returns the result 6. You should use this function with extreme care because a
runtime error will occur if the string is not a valid calculation. You can use the command Test for
valid calculation to test a string before attempting to evaluate it.
Calculate #S1 as '3*#1/15.5'
Test for valid calculation {eval(#S1)}
If flag true
Calculate TAX as eval(#S1)
End If

evalf()

evalf(fieldname|variable)
Evaluates a calculation held as a string but stores the calculation in tokenized form back in
fieldname or variable.   The function evalf() is faster than the equivalent eval; you should use it
when your code will repeat an evaluation several times. You should use it in the Set search as
calculation command and as the calculation for a window list field.
Evalf() takes a single argument that must be a fieldname or variable. If the contents of this field
or variable is the text for a valid calculation, then evalf() returns the result of the calculation, else
a runtime error occurs. At the same time, the tokenized form of the calculation is stored back in
the field or variable, so that next time the evalf() function is called, there is no need to tokenize or
check the string. Tokenizing a string is part of the interpretation process; once done, Omnis can
evaluate the calculation quickly. If you change the contents of the field or variable evalf() uses,
Omnis will recognize that the new string requires checking and tokenizing.

Test for valid calculation {evalf(SEARCH)}
If flag true
 Set search as calculation {evalf(SEARCH)}
End If
Find first on TOWN (Use search)
Calculate #S1 as 'TAX*100'
Calculate TOTAL as VALUE + evalf(#S1)

