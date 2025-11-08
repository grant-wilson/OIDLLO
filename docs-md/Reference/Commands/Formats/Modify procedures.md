Modify procedures

All

Platform:
Parameters:
Syntax:

Reversible:

NO
Format name (window or menu only)

Flag affected:

YES

Modify procedures {format-name}

This command opens the procedure design screen for the specified window or menu format. Procedure
execution continues and does not wait for the design window to be closed. Opening a procedure in design
mode first causes a Quit all procedures if one of the procedures for that format is running. The flag is
cleared if the specified format does not exist, or if it is a file, search or report format.
New format {Window/W_My}
Modify procedures {W_My}
; Opens initialization procedure for window W_My

