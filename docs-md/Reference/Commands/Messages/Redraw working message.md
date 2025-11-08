Redraw working message

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Redraw working message

This command redraws the text in the working message after evaluating any square bracket notation. Omnis
does not increment the working message count and does nothing if there is no open working message.

When a library is being debugged, the values of critical variables and fields can be monitored with a line
such as
Working message (Cancel box) {[#S1],[TOTAL], [sys(84)]}

Once the message has been displayed, the command Redraw working message is used to refresh the values
monitored in the message box.
Local variable COUNT (Number 0 dp)
Working message {COUNT = [COUNT]}
For COUNT from 1 to 100 step 1

Redraw working message

End For

