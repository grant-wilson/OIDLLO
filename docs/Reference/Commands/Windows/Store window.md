Store window

Platform:
Parameters:

All

Reversible:

NO
Open window name
Window format name

Flag affected:

YES

Syntax:

Store window {open-window-name/window-format-name}

This command stores changes to an open window into a specified window format. The format is stored in
memory only. It converts the attributes and objects for an open window into an existing window format. It
copies and converts the specified open window into the data for the specified window format. This is
particularly useful when changes have been made with the use of notation.

Saving the format
Changes made to an open window and subsequently "stored" in a window format are lost when the library
file is closed. In other words, this command stores the window format in memory only. To save the format
on disk, a separate command, that is, Save format command, must be issued. The two separate stages, that
is, storing changes in memory and saving changes to disk, allow you more flexibility and choice in
developing his library.

The Store window command is not reversible, and the flag is set if the window is successfully converted.
Runtime errors occur if the specified window or format cannot be found or if the specified format is not a
window format.

See the following example.

Open window W1
Calculate $topwind.$objs.Field1.$forecolor as 3
Store window {W1/W2}
Save format {W2}
; Note: W2 must exist at runtime

See Save format.

