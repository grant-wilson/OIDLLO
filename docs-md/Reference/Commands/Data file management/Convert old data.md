Convert old data

Platform:
Parameters:

All

Syntax:

Reversible:
¤ Test only
File or list of files
Convert old data [(Test only)] [{file1[,file2]...}]

NO

Flag affected:

YES

This command converts pre-version 2 data in a specified file to the native format for Omnis 7 version 2. If
no files are specified, those with slots in the current data file are converted.

If a specified file name does not include a data file name as part of the notation, the default data file for that
file is assumed. If the file is closed or memory-only, the command does not execute and returns with the flag
false.

If you are not running in single user mode, Omnis automatically tests for only one user logged onto the data
file (the command fails with the flag false if this is not true), and further users are prevented from logging
onto the data until the conversion completes.

If a working message with a count is open while the command is executing, the count will be incremented
at regular intervals. The command may take a long time to execute, and it is not possible to cancel
execution even if a working message with cancel box is open.

The command sets the flag if it completes successfully and clears the flag otherwise. The command is not
reversible.  If the Test only checkbox option is specified, no conversion is actually carried out. The flag is
set if at least one file has some pre-version 2 data.

Convert old data (Test only)
If flag true

Yes/No {do you want to convert the data to v2 format?}
If flag true

Convert old data

End If

Else

OK message {You must have only one user logged into the data file to

convert the data}
End If

