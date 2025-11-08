Prompt for import file

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

YES

None

Prompt for import file

This command prompts the end-user to select the name of the import file. The flag is set if the import file is
successfully selected, otherwise a Cancel clears the flag, closes the current file and closes the dialog. The
selected file is used in any subsequent Import data commands.

If the command is used as part of a reversible command block, then the import file is closed when the
procedure terminates.
Open window W_IMPORT
Prompt for import file
Prepare for import from file {dBase}
While flag true

Prepare for insert
Import data
Update files if flag set

End While
Close import file

