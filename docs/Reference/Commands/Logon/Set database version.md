Set database version

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

Server type

Set database version {server-type}

This command sets the server type or version used by the current DA Module. It should be issued after the
Start session and before the Logon to host. With Oracle5 and Oracle6, it can be issued at any time and
causes the calls to the data dictionary used by the DA Modules interface to be modified, for example
Start session {ORACLE}
Set database version {ORACLE5}

At the time of writing, the implemented Set database version parameters are:

DA Module
ORACLE
SQLSERVE
SQLINK

O7DAL
O7RDB
O7EDA
OMNISSQL

Server type(s)
ORACLE5, ORACLE6
SQLSERVE, GATEWAY
ORACLE5, ORACLE6, INGRES, SQLSERVE,
RDB, OS/2EE, AS/400, DB2, INFORMIX
None
None
None
None

