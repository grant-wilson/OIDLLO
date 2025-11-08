Queue cancel

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Queue cancel

This command queues a "cancel" event as if the user had clicked on the Cancel button or pressed the Cancel
key combination, that is, the user pressed Ctrl-break for Windows or Cmnd-period on the Macintosh. This
command takes no parameters.
; example 1
Set timer procedure (120 sec) Win/100 {Timer}
; Timer procedure to cancel enter data
Prepare for edit
Enter data
Update files if flag true
; Timer procedure for Win/100
Queue cancel
; example 2
If #CLOSE&#EDATA

SNA do not perform default action
Queue cancel
Queue close

End If

