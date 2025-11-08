Disable enter & escape keys

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

None

Disable enter & escape keys

This command disables the Enter and Escape (or Cmnd-period on the Macintosh) keys, that is, it disables
the keyboard equivalents of the OK and Cancel pushbuttons. It can be used during enter data mode to
prevent the user from prematurely updating records by hitting the Enter key, to attempt to start a new line,
for example. The option will remain set until either it is reversed with an Enable command, a new library is
selected, or it is reversed as part of a reversible block.

Before using this command in a procedure that initiates an Enter data command, ensure that the user has
some way of ending data entry, that is, by installing an OK and a Cancel pushbutton, or by using a control
procedure that detects the end of data entry.
Begin reversible block

Set library control procedure 36 {Edit control}
Disable enter & escape keys

End reversible block
Set main file {FCLIENTS}
Prepare for edit
Enter data
Update files if flag set

