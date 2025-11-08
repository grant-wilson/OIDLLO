While calculation

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Calculation

While calculation

This command starts a While–End While loop which continues while a calculated condition remains true.
When the condition is not satisfied procedure jumps out of the loop and the first command after the closing
End While command is executed. A loop which begins with a While command must terminate with an End
While, otherwise an error occurs.
While PAID = 'YES'

Call procedure MINV/10 {Delete old records}
Next
End While

See End While, While flag false, While flag true.

