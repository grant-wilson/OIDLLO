Revert format

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Format name

Revert format {format-name}

This command reads the specified format from the library file on disk into RAM, so that any changes made
to that format using the notation are lost. The flag is set if the format is successfully re-read. A runtime
error occurs if the specified format cannot be found.
Calculate $windows.MYWIND.$objs.Field1.$visible  as kfalse
; makes change to window
Open window MYWIND
Prepare for edit
Enter data
Update files if flag true
Revert format {MYWIND}
; puts window back to saved version

