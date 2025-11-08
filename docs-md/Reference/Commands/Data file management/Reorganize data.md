Reorganize data

Platform:
Parameters:

All

NO

Reversible:
¤ Test only
¤ Optimize
¤ Convert pictures
File or list of files

Flag affected:

YES

Syntax:

Reorganize data [([Test only][,Optimize][,Convert pictures])] [{file1[,file2]...}]

This command reorganizes the data for the specified file or list of files. Reorganization is the process by
which the data structures held in the Omnis data file are brought into line with the file format definitions.

The Reorganize data command reorganizes the data for the specified list of files, and is equivalent to the
option available in the Check data file window (displayed when Data File Tools in the Utilities menu is
selected).

If no list of files is specified, all the files with slots in the current data file are reorganized.

If a specified file name does not include a data file name as part of the notation, the default data file for that
file is assumed. If the file is closed or memory-only, the command does not execute and returns with the flag
false.

If you are not running in single user mode, Omnis automatically tests that only one user is logged onto the
data file (the command fails with the flag false if this is not true), and further users are prevented from
logging onto the data until the command completes.

If a working message with a count is open while the command is executing, the count will be incremented
at regular intervals. The command may take a long time to execute, and it is not possible to cancel
execution even if a working message with cancel box is open.

The command sets the flag if it completes successfully and clears the flag otherwise. The command is not
reversible.

If the Test only checkbox option is specified, no reorganization is actually carried out. The flag is set if at
least one file needs reorganization.

The Optimize checkbox option specifies whether reorganize with optimize is to be carried out. This
distributes the free space to make the data storage more efficient.

The Convert pictures checkbox option causes all pictures in the data to be converted to a shared format.
Reorganize data (Test only)
If flag true

Yes/No message {Reorganize now?}
If flag true

Reorganize data

End If

Else

OK message {No reorganization required}

End If

