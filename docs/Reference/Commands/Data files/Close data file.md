Close data file

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Internal name (of open data file)

Close data file [{internal-name}]

This command closes the open data file with the specified internal name, or closes all the open data files if
no name is specified. It sets the flag if at least one data file is closed. It clears the flag and does nothing (that
is, does not generate a runtime error) if the specified internal name does not correspond to an open data file.

