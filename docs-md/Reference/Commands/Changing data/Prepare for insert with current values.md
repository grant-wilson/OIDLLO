Prepare for insert with current values

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

YES

None

Prepare for insert with current values

This command prepares Omnis for inserting new data into the main file using the values in the current
record buffer as a starting point. The Prepare for insert with current values command differs from a Prepare
for insert command in that the fields in the main file are not cleared.

In multi-user mode, the Prepare for... commands reread the current records from the data file if another
user has edited a record. See Prepare for edit for multi-user considerations.
Set main file {ORDERS}
Prepare for insert with current values
If flag false

Quit procedure (flag clear)

End If
Enter data
Update files if flag set

See also Prepare for insert, Prepare for edit, Do not wait for semaphores, Enter data, Update files.

