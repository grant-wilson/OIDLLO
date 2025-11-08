Jump to start of loop

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None
Jump to start of loop

This command jumps to the Until or While command at the beginning of the current loop, missing out all
commands after the jump. When used in a While–End While loop, the Jump to start of loop command
jumps to the start of the loop so that Omnis can make the While test; the loop continues or terminates
depending on the result of this test. Whereas, the Break to end of loop command automatically terminates
the loop regardless of the value of the condition. Placing a Jump command outside a loop causes an error.
Repeat
Next
Prepare for edit
Enter data
If flag false

Jump to start of loop

End If
Calculate TOTAL as CREDIT

Until TOTAL>10000

See Break to end of loop.

