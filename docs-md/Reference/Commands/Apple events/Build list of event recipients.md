Build list of event recipients

Platform: Mac only
Parameters:
Syntax:

Reversible:

NO

Flag affected:

NO

None

Build list of event recipients

This command builds a list of Apple event recipients. The list is built in the current list for which the
columns must have been defined. The columns are

Column 1
Recipient tag

Column 2
Application name

At any one time, a user may have multiple recipients. The command Build list of event recipients uses the
current list to build a list of recipient tags and application names that are currently known to Omnis; one
recipient tag per row of the list.
Begin reversible block
Set current list #L1

End reversible block
Define list {#S2,#S3}
Build list of event recipients
Redraw lists

