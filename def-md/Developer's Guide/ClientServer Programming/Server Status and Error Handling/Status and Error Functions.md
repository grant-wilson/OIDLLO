Status and Error Functions

The sys() function returns error and status information from the current session.  The most important
functions are sys(131) and sys(132), which return server errors.

Function
sys(130)

sys(131)

sys(132)
sys(133)
sys(134)

sys(135)

sys(136)
sys(137)
sys(138)

Returns
the name and version of the DAM; empty if you have not issued the Start
session command
the error code of the last command sent to the server, zero for no error;
codes are specific to the server DBMS, see the DBMS documentation
the error text that corresponds to the error code
the number of columns for the current select table
the number of rows processed by the previous SQL statement; set after
INSERT, UPDATE, and DELETE statements, zero after most other
statements
the number of rows you have fetched from the select table; after selecting
all rows with Retrieve rows to file, Build list from select table, or the final
Fetch next row, corresponds to the number of rows in the select table
name of the current cursor
name of the current session
1 if there are more rows to fetch, 0 if there are none; this helps deal with
multiple select tables in SQL Server

All server errors set the flag to false.  If you get errors during an Omnis command and the error is not a
fatal Omnis error, it does not prevent execution of further commands.  You should always test the flag after
SQL commands and take the appropriate action.

Set session { CHAN_TUT }

Start session { ORACLE }

If flag false

OK Message { Start failed }

Reset cursor (Session)

Quit all procedures

End If

Set username { your_name }

Set password { your_password }

Logon to host

If flag false

OK Message { Logon failed: [sys(131)]--[sys(132)] }

Reset cursor (Session)

Quit all procedures

End If

