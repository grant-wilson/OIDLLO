# SQL Server DAM Limitations and Notes

## General Limitations

### Rdb DAM Specific Limitations

- The `Build list from select table` command does not support picture or binary data types. Use the `Fetch next row` command in a loop to work around this limitation. This is a limitation of Omnis in general, not the Rdb DAM itself.

- The Rdb DAM does not support the following cursor commands:
  - `Declare cursor`
  - `Open cursor`
  - `Set current cursor`
  - `Close cursor`
  - `Reset cursor`
  - `Prepare current cursor`
  - `Fetch` (other than next row)

- The Rdb DAM does not support the `Set SQL blob preferences` command.

- The Rdb DAM does not support the `Autocommit` or `Set transaction mode` commands.

- If you start the Macintosh Rdb DAM, logon, logoff, and then quit, you will lose 50k of memory because the SQL/Services libraries are locked in memory and never released until you exit Omnis. The workaround for this is to only start the DAM once per session. You can repeatedly login and logout without losing memory.

- `Describe table` and `Describe results` always return 24dps for numbers with zero decimal places in order to guarantee that Omnis can copy floating point columns from the server into an Omnis data file.

## SQL Server Specific Notes

### General Considerations

- SQL Server is a case-sensitive RDBMS. Check the case of the table or column names if you can see a table but cannot select anything out of it.

- SQL Server defaults to NOT NULL columns. You must initialize columns to a specific value while inserting data, or insertion will fail.

- You must run Open Client 4.0.2 on the Macintosh or 4.2 on Windows.

- You must do any character conversion explicitly in your Omnis code using character maps or other conversion functions. SQL Server does not do any character conversion.

- You cannot send a `chr(0)` character to SQL Server.

### Platform-Specific Requirements

- The alias in the interfaces file or WIN.INI must correspond to the name you use in the `Set hostname` command.

- On the Macintosh, the control panel SybaseInstall must be installed and configured properly for the DAM to work.

### Cursor Support

- The SQL Server DAM can have only a single cursor for a session, and that cursor has the session name. All the cursor commands work with that single cursor, but you cannot use the `Declare cursor` command.

- The SQL Server DAM accepts only the `Fetch next row` command, not any other Fetch command.

- The SQL Server DAM does not support multiple cursors. If you try to create one, the DAM issues an error message stating that this is not legal.

### Command Limitations

- The SQL Server DAM does not support the `Set SQL blob preferences` command.

- The SQL Server DAM does not support the `Set batchsize` command.

### Data Type and Field Binding

- SQL Server does not support binding a NULL Boolean field in Omnis to a SQL Server bit field.

- On Windows, you can bind character, binary, picture, and list fields to SQL Server columns as long as they are less than or equal to 32,767 bytes, and you can fetch data less than or equal to 32,766 bytes. The Macintosh is limited only by memory.

- Fetching pictures from SQL Server stored there by other applications, even in standard formats, is likely to cause problems, since Omnis stores all pictures in a special format, even in platform-specific graphics formats such as PICT or BMP.

- Short number 0dp has at least nine digits of precision, which fits into the four-byte server type 'int', the `createnames()` mapping type. However, in some circumstances, it is possible to put more than nine digits of data into a short number, so you must be careful about what sort of numbers you pass into the database.

- Using the `/N` qualifier with an Omnis Boolean field causes the `createnames()` function to create a string that creates a NULL bit column, but this is illegal syntax for SQL Server. Avoid using `/N` with Boolean fields in `createnames()`.

### Error Handling

- The SQL Server DAM reports errors both through the error handler and through `sys(131)` and `sys(132)` using error codes 31000-31999.

### Session Management

- The SQL Server DAM supports up to twenty-five multiple sessions in one or more libraries simultaneously. Note that some uses of the `<WRITEBLOB>` command may reduce the number.

- If the SQL Server dbprocess for a session is killed (usually because of memory problems), the DAM does not let you issue any further commands in that session except `Logoff` or `Quit`.

- When you logoff a session, the DAM resets transaction mode to automatic and database version to the default value and clears the `sys(133)`-`sys(135)` and `sys(138)` values as well.

- If you issue a `Logon to host` command in a session that is already logged on, then the DAM will immediately log off the first and establish a new logon. Because this does a full logoff, the settings for transaction mode and database version and the system flags end up with their default settings in the new logon session. You should explicitly set up the transaction mode and database version as you need.

### Select Table Behavior

- The SQL Server DAM does not ignore compute rows in select tables. If it encounters any, it simply skips over them to the next non-compute row.

- On the Macintosh platform, `sys(134)` reports the number of rows delivered to the client after Omnis has fetched the last row.

- When you reach the end of a select table (flag is set to false after the fetch), then `sys(133)` is set to the number of columns in the next select table.

### Describe Commands

- `Describe database` (tables) does not list system tables.

- `Describe database` (all varieties) does not report any errors if there are no tables. Instead, it returns an empty select table.

- `Describe table` (Columns) accepts only the name of a table. It does not support any owner, database or other qualifier in the parameter.

- The third column of `Describe table` (Columns) is set to NULL for all types except char, binary, nchar, varchar, varbinary, varnchar, text, and image. The fourth column is set to NULL for all types except the integer and money types. Columns 6 and 7 are always NULL.

- If you define an integer column (tinyint, smallint, int) as NULL in a table, then `Describe table` (Columns) reports this column as an INT (that is, as a four-byte integer) regardless of the underlying type. This is an Open Client/DB-Library limitation.

- All the `Describe table` and `Describe database` commands and the transaction commands (`Set transaction mode`, `Set autocommit`, `Commit session`, and `Rollback session`) issue a `Reset session` command.

- After issuing the command `Describe table` (Indexes), `sys(133)` reports 3 even if there are no actual rows to return, even if `<SKIPEMPTYSETS>` is on.

- You cannot use `Describe table` (Indexes) in the generic transaction mode because the stored procedure creates a table.

### Transaction Management

In automatic transaction mode, the SQL Server DAM issues no commands to provide transaction support, since SQL Server's default behavior matches the behavior Omnis defines as automatic transaction mode, and the DAM ignores the Omnis `Commit session` and `Rollback session` commands.

In the generic transaction mode, the DAM issues certain Transact-SQL statements to begin, commit, and rollback transactions on the server, so you should never begin, commit, or rollback any transactions in SQL or in stored procedures, since these cause the DAM and the server to get confused and to generate errors.

Server transaction mode is identical to automatic mode.