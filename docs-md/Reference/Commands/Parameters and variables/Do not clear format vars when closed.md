Do not clear format vars when closed

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Do not clear format vars when closed

This command prevents the format variables from being cleared or returned to their initial values when the
menu is removed or the window is closed. You place the command within a procedure for the menu or
window format you want to control. This command makes the format variables "static", that is, their values
are retained until the format needs them again.

The default option, chosen when a library is opened, is Do not clear format vars when closed so it is not
necessary to use this command except to reverse the action of Clear format variables when closed. The
format variables for all formats are cleared when the library file is closed.
Format variable FTEST (Character)
Calculate FTEST as 'Initial value'
Do not clear format vars when closed
Remove menu {M1}
;  Initial value is now held until menu re-used

