End If

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

End If

This command terminates an If statement once Omnis has executed the commands inside the If statement; it
also marks the end of the commands to be executed as part of the If...Else block. Once the commands
associated with the If...Else block have been executed, control then passes to the next command after End If.
For every If command, there should be a corresponding End If command.

When If statements are nested as shown below, each End If is associated with the corresponding previous
nested If statement.
If condition 0
[Commands]

End If
If condition 1

If condition 2

If condition 3
[Commands]

End If

End If

End If

