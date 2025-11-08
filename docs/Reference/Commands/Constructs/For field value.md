For field value

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Field name or variable
Start value
End value
Step value (default is 1)

Syntax:

For field-name from start-value to end-value step step-value

This command marks the beginning of a For loop which allows a set of procedure commands to be repeated
a number of times. The field is used as a counter and is automatically incremented by the step value each
time the End For statement is reached.

The values involved must all be numbers, preferably integers. If the Start value is greater than the End
value, and the Step value is positive, then the command will perform no loops. Similarly, no loops are
performed if the Start value is less than the End value, and the Step value is negative.

The Jump to start of loop command can be used in the For loop to continue the next iteration of the loop.
Similarly, the Break to end of loop command can be used to exit the loop prematurely.

Calculate %START as #CT
For #1 from 1 to 50 step 2

; do something

End For
Calculate %FINISH as #CT
OK message {Time for 25 is [(%FINISH-%START)/60]}
; this is the same as the next procedure

Calculate #1 as 1
Calculate %START as #CT
While #1<=50
; do something

Calculate #1 as #1+2

End While
Calculate %FINISH as #CT
OK message {Time for 25 is [(%FINISH-%START)/60]}

See also For each line in list, End For, Jump to start of loop, Break to end of loop.

