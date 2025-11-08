Send to clipboard

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

None

Send to clipboard

This command sends the output of any subsequent reports to the clipboard. The report is printed as a text-
only file and all text formatting is ignored. If two reports are sent to the clipboard, then the second report
overwrites the first. Once a report has been sent to the clipboard, another program, such as a word
processor, can be launched and the report pasted into it.

If the command is used in a reversible command block, Send to clipboard is reversed when the procedure
containing the block terminates; the output reverts to its former destination. The contents of the clipboard
are not altered by the command or its reversal.

If you want to copy pictures from a report to the clipboard, you can print the report to screen and then use
the mouse to select the area required. The standard Edit menu Copy option will then copy the graphic to the
clipboard.
Send to clipboard
Set report name Orders
Print report
; Now launch word processor and paste

