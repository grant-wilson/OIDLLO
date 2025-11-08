Send to page preview

Platform:
Parameters:

All

Reversible:
YES
¤ Do not wait for user
¤ Hide until complete
Title/left/top/right/bottom
/STACK
/CENTER

Flag affected:

NO

Syntax:

Send to page preview

[([Do not wait for user][,Hide until complete])]
[{[report-title[/left[/top[/right[/bottom]]]]]
[/STACK][/CENTER]}]

This command sends the report output to a page preview screen. This allows the final page layout to be
checked before printing. On small screens, the text is Greeked, that is, each character is represented by a
dot. The Print popup menu (displayed as a bold P in the top-right corner) is installed when the report is
printed to screen. The menu provides the options:

Print Page which prints the current page
Print Report which sends the report to the printer

The Do not wait for user option allows subsequent procedure lines to execute or allow the user to do other
things without closing the report; the default is to gray out all menus while a screen report is displayed. You
may want to have several reports on the screen for reference while doing some other work with the library.
Without the option, the user must close the window before anything else can be done. The number of open
screen reports is limited by the operating environment. Under Windows, you should refer to the OMNIS.INI
settings if you are prevented from opening enough report windows.

The Hide until Complete option suppresses the output until all the report is ready. Normally, parts of the
report can be viewed before all the records have been prepared.

Title and Position
The text parameter allows you to give each report a window title and to control its position.
Left/top/right/bottom values are used to fix the positions of the four corners to screen pixel resolution. The
STACK parameter offsets the top left-hand corner from the last report window and CENTER positions the
report in the middle of the screen, for example
Send to page preview {My Report/20/20/300/300}
Print report
Send to page preview {My Report/CENTER}

Changing the window size will mean that the window shape and size no longer reflect the paper size. If
Send to page preview is used in a reversible command block, the command is reversed when the procedure
containing the block terminates, that is, the report destination reverts to its former setting.

