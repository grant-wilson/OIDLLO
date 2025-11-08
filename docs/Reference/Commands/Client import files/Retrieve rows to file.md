Retrieve rows to file

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

None
Retrieve rows to file

This command copies the select table, row by row, into the current client import file. A Retrieve rows to file
must follow a Select statement, for example, Perform SQL {Select * from table}. Any data returned by the
remote computer is appended to the import file in tab-delimited format.

It is faster to use Retrieve rows to file than to use Fetch/Export loops.
Set client import file name {test}
Open client import file
Perform SQL {Select * from table}
Retrieve rows to file
Close client import file

See also Fetch next row, Perform SQL, Execute SQL script.

