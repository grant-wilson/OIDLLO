Test for a current record

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

File format name

Test for a current record [{file-name}]

This command tests for the presence of a current record from a specified file format. The flag is set if a
current record for the file is found and cleared if not. The flag is also cleared if the selected file is a
memory-only or a closed file. The test is carried out on the main file if no other file format is specified.
Test for a current record {FCLIENTS}
If flag false

OK message {No client record, locating first}
Find first

End If
Prepare for edit
Enter data
Update files if flag set

