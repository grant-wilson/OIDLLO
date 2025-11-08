Clear line in list

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Line number (can be a calculation, default is current line)

Clear line in list [{line-number}]

This command clears the values stored in the specified line of the current list. The line number parameter
can be specified in the form of a calculation; if it evaluates to zero or is left blank, the value of #L, the
current line number variable, is used. The flag is cleared if the list is empty or if the line is beyond the
current end of the list.

This procedure deletes the current line from the list if CREDIT value is zero:
Set current list #L2
For each line in list from 1 to #LN step 1

If lst(CREDIT)=0

Clear line in list

End If

End For
Redraw lists

