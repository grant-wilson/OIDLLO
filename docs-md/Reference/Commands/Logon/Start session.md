Start session

All

Platform:
Parameters:
Syntax:

Reversible:

NO
DA Module file name

Start session {DA-module-name}

Flag affected:

YES

This command loads the specified DA module and initializes communication between the current session
and the remote database. It takes the DA Module file name as the parameter. It is only necessary to supply
this command once per server, or after using the Quit session command.

DA Module name for Windows
On the Windows platform, Start session {XYZ} will cause Omnis to look for a dynamic link library named
XYZ.DLL, which will be loaded and used as the interface between Omnis and the remote database. After a
successful Start session, Set hostname, Set username and Set password are used to enter the parameters
required to log onto the database and Logon to host then attempts to perform the logon.

The DLLs are placed in the EXTERNAL directory by the Omnis installer. The name of the Dynamic Link
Library is given without the .DLL, for example
Start session {SQLINK}
Start session {SQLSERVE}

DA Module name for the Macintosh
On the Macintosh, the DA Module is installed in the Omnis Extensions folder. The command:
Start session {SQLSERVE}

loads the SQLSERVE DA Module and initializes the communication with the workstation interface
software.
Start session {ORACLE}

initializes communication with ORACLE and loads the ORACLE code resource on the Macintosh.
; You need plenty of memory for these...
Set current session {Server1}
Start session {O7DAL}
Set current session {Server2}
Start session {SQLINK}
Set current session {Server3}
Start session {ORACLE}
Set current session {Server4}
Start session {SQLSERVE}
; now log on to each server

