# Server-Specific Programming

Each database manager has some special features you can take advantage of through server-specific programming. Omnis provides special keywords and a command to assist you in this.

## Server-Specific Commands in Omnis

Server-specific keywords are single-word commands enclosed in angle braces:

```omnis
<WriteBlob>
```

You use the `Server specific keyword` command to send the keyword command to the server.

```omnis
Server specific keyword { <WriteBlob> }
```

This command, after evaluating square bracket notation, sends the string to the DAM, which translates the command into the appropriate server instructions. The string often includes parameters:

```omnis
Server specific keyword { <SQLMESSAGE> W_Tours/424 }
```

This command, issued to the SQL Server DAM, sets the `W_Tours/424` procedure as the error message handler for the session.

The following table lists the various server-specific keywords. For parameters and other details, see the Omnis Reference section on `Server specific keyword`. See the specific DAM sections below for guides to specific features for each DAM.

### Server-Specific Keywords by DAM

#### INFORMIX

| Server-Specific Keyword | Meaning |
|------------------------|---------|
| `QUIET` | Turns off display of errors and warnings |
| `VERBOSE` | Turns on display of errors and warnings |
| `CALL_SYSTEM` | Sends a server OS command to the server through INGRES' "CALL SYSTEM" command |

#### INGRES

| Server-Specific Keyword | Meaning |
|------------------------|---------|
| `QUIET` | Turns off display of errors and warnings |
| `PREPARE_TO_COMMIT` | Issues an INGRES "prepare to commit" command |
| `SET_DBMS_ERROR` | Issues the INGRES "SET_SQL DBMSERROR = n" command, where n is a numeric parameter |
| `SET_DXID` | Sets a distributed transaction identifier; takes the highdxid and lowdxid parameters or no parameters to clear distributed transaction operation |
| `SET_ERROR_HANDLER` | Installs an Omnis procedure to call to handle server errors passed to the DAM |
| `SET_ERROR_NO` | Issues the INGRES "SET_SQL ERRORNO = n" command, where n is a numeric parameter |
| `SET_ERRORTYPE_DBMSERROR` | Issues the INGRES "SET_SQL ERRORTYPE = n" command, where n is a numeric parameter |
| `SET_ERRORTYPE_GENERICERROR` | Issues the INGRES "SET_SQL DBMSERROR = n" command, where n is a numeric parameter |
| `SET_MESSAGEHANDLER` | Installs an Omnis procedure to call to display a message when the server notifies the DAM of an error |
| `SET_PREFETCHROWS` | Issues the INGRES "SET_SQL PREFETCHROWS = n" command, where n is a numeric parameter; you should use the `Set batch size` command in preference to this |
| `SET_SAVEQUERY` | Issues the INGRES "SET_SQL SAVEQUERY = n" command, where n is a numeric parameter |
| `VERBOSE` | Turns on display of errors and warnings |

#### Rdb

| Server-Specific Keyword | Meaning |
|------------------------|---------|
| `SETSERVERCLASS` | Issues the function `sqlsrv_set_server_class()` with the parameter; see the VAX Rdb/VMS Guide to Using SQL/Services for more details |
| `SETTRANSPORTTYPE` | Issues the function `sqlsrv_set_transport_type()` with the parameter; see the VAX Rdb/VMS Guide to Using SQL/Services for more details |

#### SQL Server

| Server-Specific Keyword | Meaning |
|------------------------|---------|
| `CALLERRORHANDLER` | Calls the current error handler for the session or the global error handler if there is no session handler |
| `CALLMESSAGEHANDLER` | Calls the current message handler for the session or the global message handler if there is no session handler |
| `DBCANCEL` | Discards all pending results in select tables; faster than `Reset session`; see section below for warning on use |
| `DBCANQUERY` | Discards a single pending result table |
| `RPC` | Defines and executes a remote procedure call (RPC); see the section below on RPCs |
| `RPCPASSWORD` | Sets a password for a remote connection; see below |
| `RPCRESULTS` | Processes output from a remote procedure call; see below |
| `SETERRORHANDLER` | Sets an Omnis procedure as session error handler |
| `SETMESSAGEHANDLER` | Sets an Omnis procedure as session message handler |
| `SETPROGRAMNAME` | Sets the SQL Server program name column in the sysprocess table to the parameter |
| `SETTIMEOUT` | Sets the number of seconds that Open client will wait for SQL Server to respond to a query; 0 sets the timeout to infinity |
| `SKIPEMPTYSETS` | Ignores empty select tables in a multiple-table sequence; see the SQL Server section below for details |
| `SQLERROR` | Sets an Omnis procedure as global error handler |
| `SQLMESSAGE` | Sets an Omnis procedure as global message handler |
| `WRITEBLOB` | Updates a binary large object (blob) in a SQL Server database; see the section below for details |

#### EDA/SQL

| Server-Specific Keyword | Meaning |
|------------------------|---------|
| `ACCEPT` | Retrieves error messages into a variable; see the EDA/SQL section below |
| `RPC` | Executes a remote procedure call on the server; see the EDA/SQL section below |
| `WAIT` | Waits for any currently executing remote procedure to finish processing (see the EDA/SQL section below) |

#### SequeLink

| Server-Specific Keyword | Meaning |
|------------------------|---------|
| `EURODATE` | Sets European-style dates for input formats |
| `USADATE` | Sets USA-style dates for input formats |

## The server() Function

The `server()` function takes a parameter in which you request information from the DAM about the server. You can use the `Calculate` command to place the result in an Omnis variable:

```omnis
Calculate RESULT as server('Version')  ;; Returns the version number of the active

;; Connects external

Calculate PATH as server('Path')  ;; Directory path of the external

Calculate API as server('vendorAPI')  ;; Directory path of server API if available
```

### Common server() Parameters

Every DAM handles the following set of `server()` parameters:

- `VERSION` – the version string, same as `sys(130)`
- `VENDORAPI` – the version string of the client API with which the DAM compiled
- `PATH` – the file path to the DAM
- `FILE` – the name of the DAM file
- `DAM` – the name of the DAM

### DAM-Specific server() Parameters

#### INFORMIX

| Server() Parameter | Meaning |
|-------------------|---------|
| `SQLWARN0-SQLWARN7` | Each returns the corresponding member of the SQLWARN structure in the SQLCA |
| `SQLERRD0-SQLERRD5` | Each returns the corresponding member of the SQLERRD structure in the SQLCA |

#### INGRES

These parameters return the value corresponding to the INGRES command "INQUIRE_SQL x", where x is the topic suggested by the parameter:

- `DBMSERROR`
- `ENDQUERY`
- `ERRORNO`
- `ERRORTEXT`
- `MESSAGENUMBER`
- `MESSAGETEXT`
- `OBJECT_KEY`
- `PREFETCHROWS`
- `ROWCOUNT`
- `SAVEQUERY`
- `TABLE_KEY`
- `TRANSACTION`

#### SQL Server

| Server() Parameter | Meaning |
|-------------------|---------|
| `GETDATABASEVERSION` | Database version for current session; see section on Logging On above |
| `GETERRORHANDLER` | Returns the name of the current session's error handler, if any, in standard format: `name/number` |
| `GETLOGGEDON` | Returns Boolean YES if the session is logged on, NO if not |
| `GETMESSAGEHANDLER` | Returns the name of the current session's message handler, if any, in standard format: `name/number` |
| `GETPROGRAMNAME` | Returns the program name set with the `<SETPROGRAMNAME>` server-specific keyword or the name of the library that first loaded the DAM; no longer than thirty characters |
| `GETRETURNSTATUS` | Returns status code from stored procedure after all data in the select table or tables is fetched |
| `GETSKIPEMPTYSETS` | Returns YES if you have set on the `<SKIPEMPTYSETS>` server-specific keyword, NO if not, and NOCOLUMNS if that option is set (see the keyword below for details) |
| `GETSQLERROR` | Returns the name of the global error handler, if any, in the standard format: `name/number` |
| `GETSQLMESSAGE` | Returns the name of the global message handler, if any, in the standard format: `name/number` |
| `GETTIMEOUT` | Returns 0 if no timeout is set, otherwise returns the timeout period set with the `<SETTIMEOUT>` server-specific keyword |
| `GETTRANSACTIONMODE` | Returns "AUTOMATIC", "SERVER", or "GENERIC" depending on the current transaction mode |

#### EDA/SQL

| Server() Parameter | Meaning |
|-------------------|---------|
| `EXECUTING` | Returns 1 if the RPC in the current session is still working; returns 0 when all messages and answer sets the RPC creates are available for processing. You must make this call for every RPC in order to make the results available |
| `SERVERERROR` | Returns 1 if the error occurred on the server and 0 if the error was local |

#### ODBC

| Server() Parameter | Meaning |
|-------------------|---------|
| `DBMSNAME` | Returns the name of the server DBMS |
| `DBMSVERSION` | Returns the version of the server DBMS |
| `DRIVERNAME` | Returns the name of the ODBC driver |
| `DRIVERVERSION` | Returns the version of ODBC.DLL and the ODBC driver |