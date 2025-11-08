Prompt for page setup

Platform: Mac only
Parameters:
Syntax:

Reversible:

NO

Flag affected:

YES

None

Prompt for page setup

This command displays the Printer page setup dialog box. This dialog allows the page size, the orientation
and the printer's effects to be chosen before a report is printed. The flag is set if the dialog is closed by
clicking on the OK pushbutton. Cancel clears the flag and leaves the page parameters unchanged.
; Note command is for Mac only
Prompt for page setup
If flag true

Print report

End If
; You will need to repeat the Prompt
; to reset the page setup to its former values

