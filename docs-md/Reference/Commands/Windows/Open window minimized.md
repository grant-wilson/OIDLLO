Open window minimized

Platform:
Parameters:

All

Reversible:

YES
Window format name
Parameters list

Syntax:

Open window minimized window-name

[(parameter1[,parameter2]...)]

Flag affected:

NO

This command opens the specified window as a minimized icon shown at the bottom of the application
window (the Finder window on the Macintosh). If the specified window is already open, this command
minimizes the window. When reversed this command restores the window to its original size. When this
command is executed a #MINIMIZED event is not sent to the target window.
Open window MyWin1/20/30/270/230
; enter data, etc.
Open window minimized MyWin1
; reduces window to an icon at the bottom of screen

