Queue tab

Platform:
Parameters:
Syntax:

All

Reversible:
¤ Shift

Queue tab [(Shift)]

NO

Flag affected:

NO

This command queues a "tab" or "shift-tab" event. It simulates a user-generated tab event. With the Shift
option, it simulates a shift-tab keypress.
; Field procedure for field on a window
; to simulate auto tab when the
; 6th character is entered
; $keyevents must be true (see attributes)
If #BEFORE

Calculate COUNTER as 0

Else If #KEYPRESS

Calculate COUNTER as COUNTER + 1
If COUNTER >= 4
Queue tab

End If

End If

