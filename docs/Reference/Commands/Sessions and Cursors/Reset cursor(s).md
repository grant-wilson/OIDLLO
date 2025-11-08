Reset cursor(s)

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Current, Session, or All option (Current is the default)

Reset cursor(s) (Current|Session|All)

This command resets the specified cursor(s) for a server. It has three possible values:  Current, Session or
All.

The Current option clears or empties the SQL buffer, the error status and select table for the current cursor.

The Session option resets all cursors in the session containing the current cursor.

The All option resets all the open cursors.
Reset cursor(s) (Current)
Perform SQL {Select * from elements}
Build list from select table
If [#LN]>0

OK message {[#LN] records found}

Else

OK message {No records found}

End If

