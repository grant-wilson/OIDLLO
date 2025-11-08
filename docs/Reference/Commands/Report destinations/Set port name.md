Set port name

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

YES

Port name

Set port name {port-name}

This command specifies the name of the port to be used with subsequent input or output via the port. The
flag is set if the port is successfully selected. The command should follow a Send to port command.

The baud rate and other parameters for the port can be set using the Set port parameters command.

If the command is used in a reversible command block, then the port is closed when the procedure
terminates.
Set report name RPORT
Send to port
; First, for the Macintosh
Set port name {1 (Modem port)}
; For Windows, use {Com2:} and so on
Set port parameters {1200,n,7,2}
Print report

See Send to port, Set port parameters.

