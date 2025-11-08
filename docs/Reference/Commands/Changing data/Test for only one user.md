Test for only one user

All

Platform:
Parameters:
Syntax:

Reversible:
¤ All data files

NO

Test for only one user [(All data files)]

Flag affected:

YES

This command tests whether the current data file is being used by a single user. The flag is set if only one
user is using the data file.

If the All data files check box option is selected, all open data files are tested for a single user. The flag is
cleared if any one data file has more than one user.

If the flag is set, further workstations are prevented from logging on to the tested data file(s) until the
procedure containing the test command is terminated. The workstations will see a padlock cursor until the
procedure terminates.

Omnis always sets the flag if the program is running in single user mode. Under Windows, this means that
the data is on a DOS volume without the SHARE command having been run.
Test for only one user
If flag false

OK message {Sorry, option not allowed}
Quit procedure (flag clear)

End If
Call procedure INVOICES/99

