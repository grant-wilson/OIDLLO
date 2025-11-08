Prepare current cursor

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

None

Prepare current cursor

This command sends the SQL statement given to the current cursor to the DA Module (Server) in order that
it can interpret and understand the statement. This is normally done implicitly as part of an execute, but can
be made explicit using this command. Consider that a statement has 3 stages:

1.  Prepare—always needed

2.  Execute—always needed

3.  Describe—only needed if the statement has results, a Select, for example

An Omnis Execute SQL script performs parts 1.) and 2.), whereas Prepare current cursor performs part 1.)
only, leaving part 2.) to be performed by the Execute. Part 3.) is always performed as the first action of a
Fetch.

