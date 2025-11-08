Set username

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Server user name

Set username {user-name}

This command sets the username for logging onto a remote database server. A simple logon sequence for a
local ORACLE database is:
Start session {ORACLE}
If flag true

Set username {Scott}
Set password {Tiger}
Logon to host
If flag false

OK message {Error logging on: [sys(132)]}

End If

Else

OK message {Can't start ORACLE}

End If

The format for the username string when using a remote ORACLE server is:
username/password@driver_prefix:database_string

