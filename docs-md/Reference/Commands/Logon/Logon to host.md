Logon to host

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

None

Logon to host

This command issues a logon to the current session. If you have correctly supplied the Set hostname, Set
username and Set password commands, Omnis will log onto the remote computer and will initialize
communications with the server.
Set username {SA}
Set password {Lion}
Set hostname {Serve300}
Logon to host
If flag false

OK message {Logon failed}

Else

OK message {Logon was successful}

End If

There are some important differences in the way the logon parameters are specified for different servers,
and you should refer to the Omnis Developer's Guide for details.

