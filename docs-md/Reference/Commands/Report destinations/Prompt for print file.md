Prompt for print file

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

YES

None
Prompt for print file

This command displays the Select print file dialog box. The flag is set if the print file is successfully
selected. If the print file exists already, a further dialog allows you to delete it. If the user cancels, the flag is
cleared and the print file is closed.

If the command is used in a reversible command block, then the print file is closed when the procedure
terminates.
Prompt for print file
If flag true

Send to file
Set report name r_addresses

End If
Print report

