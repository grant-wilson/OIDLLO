Update files if flag set

All

Platform:
Parameters:
Syntax:

Reversible:
NO
¤ Do not cancel pfu (prepare for update)

Flag affected:

YES

Update files if flag set [(Do not cancel pfu)]

This command writes the current values in the current record buffer to disk if the flag is set, that is, true.
This is a variation on the Update files command. It is equivalent to:
If flag true

Update files

End If

When the command follows an Enter data command, the Prepare for update mode is canceled, and the
record is stored on disk if the user clicks OK or presses the Return/Enter key.

See Update files.

