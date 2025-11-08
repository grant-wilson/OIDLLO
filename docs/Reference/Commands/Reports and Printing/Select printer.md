Select printer

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Printer name (this parameter Windows only)

Select printer {printer-name}

This command prompts the end-user to select a printer. When running under Windows, selecting this
command displays a list of all installed printer drivers from which the required printer can be chosen. The
flag is set when the printer is selected.

On the Macintosh (printer name is not specified), the Chooser is opened, but since procedure execution does
not pause while the user makes a choice from the available printers, the following example does not work.

Note that the function sys(101) returns the name of the current printer.
; Windows version
Select printer {POSTSCRIPT Printer}
If flag true

Prompt for report
Prompt for destination
If flag true

Print report

End If

End If

See Prompt for destination.

