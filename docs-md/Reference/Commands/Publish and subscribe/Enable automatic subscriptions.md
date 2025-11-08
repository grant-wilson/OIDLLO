Enable automatic subscriptions

Platform: Mac only
Parameters:
Syntax:

Reversible:

YES

Flag affected:

YES

None
Enable automatic subscriptions

This command turns on the automatic update of all subscribed fields. It affects only those fields which have
been subscribed automatically. The command can be reversed by using Disable automatic subscriptions and
if used within a reversible block, the Enable automatic subscriptions command is reversed, restoring the
automatic publications to their former state when the procedure terminates.

When a library is launched, automatic subscriptions are enabled. If System 7 is not running, the command
clears the flag and does nothing.
Subscribe field CNAME {HD80:Public:Sales-Name}
Subscribe field CTOTAL {HD80:Public:Sales-Total}
Set subscriber options (Subscribe automatically) {CNAME,CTOTAL}
.
.
Enable automatic subscriptions
Prepare for edit
Enter data
Update files if flag set
Disable automatic subscriptions

