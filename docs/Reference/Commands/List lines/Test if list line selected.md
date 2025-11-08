Test if list line selected

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Line number (can be calculation, default is current line)

Test if list line selected [{line-number}]

This command tests the specified line of the current list and sets the flag if it is selected. You can specify a
particular line in the list by entering either a number or a calculation. If the number is not specified, the test
is performed on the current line of the list, that is, the line number held in #L. The following example loads
the current line of the list if it has been selected:
Set current list #L1
Test if list line selected
If flag true

Load from list

Else

Quit procedure (flag clear)

End If

See also Select list line(s), Deselect list line(s), Save selection for line(s).

