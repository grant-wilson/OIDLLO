q DAL with SYBASE on the VAX with ADSP shows 0 for the number of rows processed by the insert

instead of 1

EDA/SQL
q If you don't turn off 32-bit addressing when using the EDA/SQL DAM on a Macintosh, sys(131) can

return Error -9, Fatal error:  Cannot initialize EDA/Link

q On the Macintosh, if the EDALINK.CFG file does not exist in the Preferences folder inside the

System Folder with System 7, or inside the System Folder with System 6, or if another application has
this file open, sys(131) returns Error -7, Fatal error: Error connecting to server

q You must use server version 1.1 or greater and EDA/Link version 1.3 or greater when using DECnet
for Windows and trying to communicate with a VAX/VMS machine; Omnis may hang or crash on a
query with version 1.0 servers or earlier versions of EDA/Link

q SQL statements that you pass to the EDA/SQL DAM must conform to the dialect of SQL that
EDA/SQL supports; the DAM will not pass through native SQL to the target databases

q EDA/SQL does not accept the SQL statement CREATE TABLE, so you cannot use the createnames()

function

q The Rdb DAM does not support the cursor commands Declare cursor, Open cursor, Set current cursor,

Close cursor, Reset cursor, Prepare current cursor, Fetch (other than next row)

q The Rdb DAM does not support the command Set SQL blob preferences

q The Rdb DAM does not support the Autocommit or Set transaction mode commands or the Commit or

Rollback current session commands

The following Omnis commands do nothing when you use the EDA/SQL DAM:
q Describe table (Indexes)
q Set batch size

Two system functions have special behavior when you use EDA/SQL:
q Sys(131):  This function returns the most recent EDA error code.
q Sys(134):   The EDA/SQL DAM reports the number of rows in the current select table as the return
from this function; for SQL commands that return no data, the DAM returns 0 from this function.
Some commands that do return data also set Sys(134) to 0

