# Connecting and Disconnecting from the Server

To connect to the server once you have a session, you need to execute a series of commands to establish the connection and logon to the server and database manager. The sequence of commands includes:

```omnis
Set current session { session name }  ;; optional for single session
Start session { DAM name }
Set database version { database version }
Set hostname { host name }
Set username { user name }
Set password { password }
```

The `Set session` command establishes the session with session name, as discussed above.

> **Note:** If you don't need multiple sessions, you don't need to use the `Set session` command. You won't get a meaningful session name in error messages, though. If you use the default database version or a DAM with no database version parameters, you don't need to use the `Set database version` command.

## Setting SQL Separators

You can set up one option for the session: the SQL separators. SQL numbers by standard have no thousands separator and use the period as a decimal separator. Certain DAMs may use these. You need to be sure the separators are compatible with those in Omnis. You can use the `Set SQL separators` command to set these. See the Omnis Reference.

> **Warning:** Do not use identical thousand and decimal separators, as this will lead to serious problems in the server's processing of your data.

## Starting a Session

The `Start session` command loads and initializes the DAM and associates the session with the DAM, pointing you at the specific kind of database server. The following table shows the keyword to use in the `Start session` command for the different DAMs. Note that the keywords often begin with an O, the letter O not the number 0; this stands for "Omnis."

| DAM | Start Session Keyword |
|-----|----------------------|
| DAL | O7DAL |
| EDA/SQL | O7EDA |
| INFORMIX | O7INFORM |
| INGRES | INGRES |
| ODBC | O7ODBC |
| Omnis SQL | OMNISSQL |
| ORACLE | ORACLE |
| Rdb | O7RDB |
| SequeLink | SQLINK |
| SQL Server | SQLSERVE |