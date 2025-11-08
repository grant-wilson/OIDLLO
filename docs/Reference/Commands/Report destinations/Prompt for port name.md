Prompt for port name

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

YES

None

Prompt for port name

This command displays the Set port dialog box which allows the end-user to select the port name. The flag
is set if the port is successfully selected; if the user cancels, the flag is cleared and the port closed. The baud
rate and other parameters for the port can be set using the Set port parameters command.

If the command is used in a reversible command block, then the port is closed when the procedure
terminates.
Open window WIMPORT
Prompt for port name
Prepare for import from port {Delimited (commas)}
While flag true

Prepare for insert
Import data
Update files if flag set

End While
Close port

