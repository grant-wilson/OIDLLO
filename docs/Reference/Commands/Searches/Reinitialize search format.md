Reinitialize search format

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Reinitialize search format

This command reloads the current search definition into memory. The Reinitialize search format command
is useful if square bracket notation has been used in the search format. The square bracket expressions are
re-evaluated using current field values before reloading the search definition. Each find table keeps its own
copy of the search conditions so you must re-issue the Find command if a search needs re-initializing.

For example, a search format uses the comparison line TOWN Begins with [#S5]. Window WSTARTS is
used to allow the user to specify a value for #S5.

Set search name STOWN
Repeat

Open window WSTARTS
Enter data
Close window WSTARTS
If flag true

Reinitialize search format
Call procedure 34 {Print reports}

End If

; We assume no rev. blocks in window init. procedure to change flag
until flag false

