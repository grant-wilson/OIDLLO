Server-Specific Programming

Each database manager has some special features you can take advantage of through server-specific
programming.  Omnis provides special keywords and a command to assist you in this.

Server-Specific Commands in Omnis

Server-specific keywords are single-word commands enclosed in angle braces:

<WriteBlob>

You use the Server specific keyword command to send the keyword command to the server.

Server specific keyword { <WriteBlob> }

This command, after evaluating square bracket notation, sends the string to the DAM, which translates the
command into the appropriate server instructions.  The string often includes parameters:

Server specific keyword { <SQLMESSAGE> W_Tours/424 }

This command, issued to the SQL Server DAM, sets the W_Tours/424 procedure as the error message
handler for the session.

The following table lists the various server-specific keywords.  For parameters and other details, see the
Omnis Reference section on Server specific keyword.  See the specific DAM sections below for guides to
specific features for each DAM.

DAM
INFORMIX

INGRES

Server-Specific Keyword
QUIET
VERBOSE
CALL_SYSTEM

QUIET
PREPARE_TO_COMMIT

SET_DBMS_ERROR

SET_DXID

SET_ERROR_HANDLER

SET_ERROR_NO

SET_ERRORTYPE_
DBMSERROR
SET_ERRORTYPE_
GENERICERROR

Meaning
Turns off display of errors and warnings
Turns on display of errors and warnings
Sends a server OS command to the server
through INGRES’ “CALL SYSTEM” command
Turns off display of errors and warnings
Issues an INGRES “prepare to commit”
command
Issues the INGRES “SET_SQL DBMSERROR =
n” command, where n is a numeric parameter
Sets a distributed transaction identifier; takes the
highdxid and lowdxid parameters or no
parameters to clear distributed transaction
operation
Installs an Omnis procedure to call to handle
server errors passed to the DAM
Issues the INGRES “SET_SQL ERRORNO = n”
command, where n is a numeric parameter
Issues the INGRES “SET_SQL ERRORTYPE =
n” command, where n is a numeric parameter
Issues the INGRES “SET_SQL DBMSERROR =
n” command, where n is a numeric parameter

DAM
INGRES
(contd)

Server-Specific Keyword
SET_MESSAGEHANDLER

SET_PREFETCHROWS

Rdb

SET_SAVEQUERY

VERBOSE
SETSERVERCLASS

SETTRANSPORTTYPE

SQL Server

CALLERRORHANDLER

CALLMESSAGEHANDLER

Meaning
Installs an Omnis procedure to call to display a
message when the server notifies the DAM of an
error
Issues the INGRES “SET_SQL
PREFETCHROWS = n” command, where n is a
numeric parameter; you should use the Set batch
size command in preference to this
Issues the INGRES “SET_SQL SAVEQUERY =
n” command, where n is a numeric parameter
Turns on display of errors and warnings
Issues the function sqlsrv_set_server_class() with
the parameter; see the VAX Rdb/VMS Guide to
Using SQL/Services for more details
Issues the function sqlsrv_set_ transport_type()
with the parameter; see the VAX Rdb/VMS Guide
to Using SQL/Services for more details
Calls the current error handler for the session or
the global error handler if there is no session
handler
Calls the current message handler for the session
or the global messsage handler if there is no
session handler

DAM
SQL Server
(contd)

Server-Specific Keyword
DBCANCEL

DBCANQUERY
RPC

RPCPASSWORD

RPCRESULTS

SETERRORHANDLER
SETMESSAGEHANDLER

SETPROGRAMNAME

SETTIMEOUT

SKIPEMPTYSETS

SQLERROR

Meaning
Discards all pending results in select tables;
faster than Reset session; see section below for
warning on use
Discards a single pending result table
Defines and executes a remote procedure call
(RPC); see the section below on RPCs
Sets a password for a remote connection; see
below
Processes output from a remote procedure call;
see below
Sets an Omnis procedure as session error handler
Sets an Omnis procedure as session message
handler
Sets the SQL Server program name column in
the sysprocess table to the  parameter
Sets the number of seconds that Open client will
wait for SQL Server to respond to a query; 0 sets
the timeout to infinity
Ignores empty select tables in a multiple-table
sequence; see the SQL Server section below for
details
Sets an Omnis procedure as global error handler

DAM
SQL Server
(contd)

Server-Specific Keyword
SQLMESSAGE

WRITEBLOB

EDA/SQL

ACCEPT

RPC

WAIT

SequeLink

EURODATE
USADATE

Meaning
Sets an Omnis procedure as global message
handler
Updates a binary large object (blob) in a SQL
Server database; see the section below for details
Retrieves error messages into a variable; see the
EDA/SQL section below
Executes a remote procedure call on the server;
see the EDA/SQL section below
Waits for any currently executing remote
procedure to finish processing (see the EDA/SQL
section below
Sets European-style dates for input formats
Sets USA-style dates for input formats

The server() function takes a parameter in which you request information from the DAM about the server.
You can use the Calculate command to place the result in an Omnis variable:

Calculate RESULT as server('Version')

; Returns the version number of the active

; Connects external

Calculate PATH as server('Path')

; Directory path of the external

Calculate API as server('vendorAPI')

; Directory path of server API if available

Every DAM handles the following set of server() parameters:

q VERSION

the version string, same as sys(130)

q VENDORAPI

the version string of the client API with which the DAM compiled

q PATH

the file path to the DAM

q FILE

the name of the DAM file

q DAM

the name of the DAM

DAM
INFORMIX

Server() Parameter
SQLWARN0-SQLWARN7

SQLERRD0-SQLERRD5

INGRES

DBMSERROR

Meaning
Each returns the corresponding member of the
SQLWARN structure in the SQLCA
Each returns the corresponding member of the
SQLERRD structure in the SQLCA
These parameters return the value corresponding
to the INGRES command “INQUIRE_SQL x”,
where x is the topic suggested by the parameter

ENDQUERY
ERRORNO
ERRORTEXT
MESSAGENUMBER
MESSAGETEXT
OBJECT_KEY
PREFETCHROWS
ROWCOUNT
SAVEQUERY
TABLE_KEY
TRANSACTION

DAM
SQL Server

Server() Parameter
GETDATABASEVERSION

GETERRORHANDLER

GETLOGGEDON

GETMESSAGEHANDLER

GETPROGRAMNAME

GETRETURNSTATUS

GETSKIPEMPTYSETS

GETSQLERROR

Meaning
Database version for current session; see section
on Logging On above
Returns the name of the current session’s error
handler, if any, in standard format:
name/number
Returns Boolean YES if the session is logged on,
NO if not
Returns the name of the current session’s
message handler, if any, in standard format:
name/number
Returns the program name set with the
<SETPROGRAMNAME> server-specific
keyword or the name of the library that first
loaded the DAM; no longer than thirty characters
Returns status code from stored procedure after
all data in the select table or tables is fetched
Returns YES if you have set on the
<SKIPEMPTYSETS> server-specific keyword,
NO if not, and NOCOLUMNS if that option is
set (see the keyword below for details)
Returns the name of the global error handler, if
any, in the standard format:  name/number

DAM
SQL Server
(contd)

Server() Parameter
GETSQLMESSAGE

GETTIMEOUT

GETTRANSACTIONMODE

EDA/SQL

EXECUTING

ODBC

SERVERERROR

DBMSNAME
DBMSVERSION
DRIVERNAME
DRIVERVERSION

Meaning
Returns the name of the global message handler,
if any, in the standard format:  name/number
Returns 0 if no timeout is set, otherwise returns
the timeout period set with the <SETTIMEOUT>
server-specific keyword
Returns “AUTOMATIC”, “SERVER”, or
“GENERIC” depending on the current
transaction mode
Returns 1 if the RPC in the current session is still
working; returns 0 when all messages and answer
sets the RPC creates are available for processing.
You must make this call for every RPC in order
to make the results available
Returns 1 if the error occurred on the server and
0 if the error was local
Returns the name of the server DBMS
Returns the version of the server DBMS
Returns the name of the ODBC driver
Returns the version of  ODBC.DLL and the
ODBC driver

