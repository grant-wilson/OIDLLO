Prompt for sort fields

Platform:
Parameters:
Syntax:

All

Reversible:

NO
Report format name
Prompt for sort fields report-name

Flag affected:

YES

This command opens the Sort fields dialog for the specified report format. It operates in the same way as the
Sort Fields option in the Modify menu of the report designer. It allows the user to modify the sort fields
and main file/list setting for the current report.
Yes/no message {Do you want to change the sort fields for [sys(80)]?}
If flag true

Prompt for sort fields [sys(80)]

End if
Call procedure 44 {Print}

