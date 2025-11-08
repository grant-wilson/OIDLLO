Working message

Platform:
Parameters:

All

Reversible:
¤ High position
¤ Large size
¤ Cancel box
¤ Repeat count
Message (text)

NO

Flag affected:

NO

Syntax:

Working message

[([High position][,Large size][,Cancel box][,Repeat count])] [{message}]

This command displays a message, usually to indicate that the computer is working or waiting for input. An
alternating icon indicates that the computer is busy. A working message automatically closes when the
procedure quits and control returns to the user.

If a working message is placed in a loop with a Cancel button, pressing the Escape key or Cmnd-period on
the Macintosh or clicking on Cancel quits all procedures. However, if you first execute the command
Disable cancel test at loops, an orderly exit can be implemented.

Begin reversible block

Disable cancel test at loops

End reversible block
Repeat

Working message (Cancel box)
If canceled

Break to end of loop

End If
Calculate #1 as #1+1

Until flag true
OK Message {All done}

If Disable cancel test at loops is executed before the loop, the cancel is detected only on executing the
Working message command.

A Repeat count option is available with the Working message command. It causes the value of an internal
counter to be displayed. The counter indicates the number of times a particular Working message has been
encountered. If the command is in a Repeat loop, the counter increments at each pass of the loop.
Repeat

Working message (Repeat count) {FIELD = [FIELD]}
Redraw working message
Call procedure MINV/20

Until DONE=1

