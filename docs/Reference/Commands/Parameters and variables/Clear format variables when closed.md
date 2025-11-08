Clear format variables when closed

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None
Clear format variables when closed

This command causes any format variables to be cleared when the menu is removed or the window closed
and frees the memory used for the format variables. You place the command within a procedure for the
menu or window format you want to control.

The default option is Do not clear format vars when closed, that is, the values are held in memory until the
format requires them again. The format variables for all formats are cleared when the library file is closed.
50. Menu line
--------------
Format variable FVAR1 (Character)
Calculate FVAR1 as 'First'
Clear format variables when closed
; FVAR1 is 'First'. Now call another format
Call procedure STARTUP/50
; In Startup 50 remove MENU1
; When you run MENU1/50 again the FVAR1 value will
; start empty.

