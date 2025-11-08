Set password

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Server password

Set password {password}

This command sets the password of the remote database server. This password should not be confused with
any passwords required by the file server or operating system software. A simple logon sequence for a local
ORACLE database is:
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

