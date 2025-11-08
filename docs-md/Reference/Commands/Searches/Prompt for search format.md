Prompt for search format

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

YES

None

Prompt for search format

This command displays the dialog box which enables the user to choose a search format. If more than one
library is open, the searches visible to the current library (that is, search formats in the current library plus
those marked as external in other libraries) are listed. The dialog also allows the end-user to modify, create
and delete search formats.

If the user selects a search name, then Omnis sets the flag. If a search is cleared or the window closed
without selecting a search, the flag is cleared. This enables the report to be printed without a search.

When used in a reversible command block, the original search format is restored when the procedure
terminates.
Prompt for report
Prompt for search format
If flag true

Print report

End If

