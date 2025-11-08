End While

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

End While

This command marks the end of a While loop. When the condition specified at the start of the loop is not
fulfilled (testing the flag or calculation) the command after the End While command is executed. Each loop
which begins with a While command must terminate with an End While command, otherwise an error
occurs.
; Prints out an OK message "#1=3"
Calculate #1 as 1
Repeat

Calculate #1 as #1+1

Until #1 >= 3
OK message {#1=[#1]}
; Prints out an OK message "#1=4"
Calculate #1 as 1
While #1 <= 3

Calculate #1 as #1+1

End While
OK message {#1=[#1]}

