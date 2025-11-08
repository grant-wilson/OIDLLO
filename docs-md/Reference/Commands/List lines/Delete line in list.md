Delete line in list

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Line number (can be calculation, default is current line)

Delete line in list [{line-number}]

This command deletes the specified line of the current list by moving all the lines below the specified line
up one line. If the line number is not specified or if it evaluates to 0, the current line #L is deleted. The line
in a list selected by the user can determine the value of #L and is the line deleted if no parameters are
specified. #L is unchanged by the command unless #L was the final line and that line is deleted; in this case
#L is set to the new final line number. The command never releases any of the memory used by the list.

The flag is cleared if the list is empty or if the line is beyond the current end of the list; otherwise, the flag is
set.

This example deletes the first five lines of the current list. #1 is used as a counter; each time through the
loop, the first line is deleted and all the following lines move up one line
Calculate #1 as 5  ;; #1 is the loop counter
Calculate #L as 1
Repeat

Delete line in list  ;; deletes line number #L
Calculate #1 as #1-1

Until #1=0
; #L is still equal to 1

