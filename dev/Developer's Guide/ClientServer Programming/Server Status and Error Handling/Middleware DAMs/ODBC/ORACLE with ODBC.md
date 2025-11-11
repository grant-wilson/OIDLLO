# ODBC

## SQL Server with ODBC

Before using the ODBC DAM with SQL Server, make sure that you have installed the proper stored procedures at the server, as the ODBC driver installation procedure directs.

### Showcase ODBC

If you do not enable journaling for an object at the server, and your setting for `IsolationLevel` is "Read Uncommitted" (the default), you must set `ReadUncommitted=*NONE` in the ODBC.INI file; otherwise, you will receive the error message "object-name in library-name not valid for operation" when you refer to the object. This setting disables rollbacks, but note that without journaling, a rollback is not possible in any case. Additionally, if your setting for `IsolationLevel` is "Read Committed" or "Repeatable Read" and you do not enable journaling for an object, any reference to that object causes the above error.

## Oracle with ODBC

- The ODBC DAM currently does not provide for transfer of data values larger than 32K bytes
- Describe database (tables) accepts `[qualifier.]tablename` as the parameter
- The `Describe results` and `Describe table` (columns) commands generally report column size only for character and numeric or decimal data. In these cases, the commands report the actual display width of the field. For fields of other types, such as "INTEGER", the commands report the internal storage size
- `Set database version` does not accept any parameters