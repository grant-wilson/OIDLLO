# Rdb

## Error Messages

### -2003 Network returned an error. SQLERRD[0]: 3 SQLERRD[2]: 0

The SQL/Services server may not be running, even if Rdb is. Verify that the process `SQLSRV$SERVER` is running on the host. If it is not running, use the startup script `SYS$STARTUP:SQLSRV$STARTUP.COM` to restart the server. See the VAX Rdb/VMS Installation Guide for more information. If `SQLERRD[0]` is not 3, then there may be some other error. Try to login a few more times, then reboot your workstation.

### -2033 No process is available

The server system has exceeded the maximum number of servers. Try another time, or see Chapter 6 of the VAX Rdb/VMS Guide to Using SQL/Services for information on how to raise the MAX parameter(s) in the server configuration file.

### -1020 %RDB-BAD_DB_FORMAT, SQL$DATABASE does not reference a database known to Rdb

You see this on the first SQL statement. You must use the SQL statement `ATTACH` to tell Rdb which database you want to use. See the VAX Rdb/VMS SQL Reference Manual for information on the `ATTACH` statement.

## Advice

- Do not start DECnet after exiting Windows; reboot your machine first

- Your version of SQL/Services must be 4.1 or higher, and the file `SQSAPIW.DLL` must have a date of November 18, 1991, or later

- Autocommit does nothing; you must use explicit `Commit current session` and `Rollback current session` commands to end a transaction

- `Describe results` does not support Column 5 (null/not null)

- `Describe table (Columns)` does not support Column 5 (null/not null)

- You can insert or update `LIST OF BYTE VARYING` columns only with indirect bracket notation (bind variables); this is a limitation of Rdb in general, not the Rdb DAM itself

- Expressions cannot reference `LIST OF BYTE VARYING` columns; only `NULL`/`NOT NULL` predicates can reference `LIST OF BYTE VARYING` columns; again, this is a limitation of Rdb in general, not the Rdb DAM itself

- You cannot select two columns with the same column name at the same time if one or both is a `LIST OF BYTE VARYING` column. You can work around this limitation by creating a view that renames one of the columns, and then selecting from the view instead of from the base table

- Omnis will automatically disable batch size (set with `Set batch size`) when a `LIST OF BYTE VARYING` column is in the result set. Omnis enables the same batch size if the next result set does not contain a `LIST OF BYTE VARYING` column. This is a limitation of Rdb in general, not the Rdb DAM itself. Since the `Describe table (Columns)` command uses a select statement that always contains a `LIST OF BYTE VARYING` column, Omnis always disables batch size in a result set that the `Describe table (Columns)` command creates