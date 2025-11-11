# EDA/SQL DAM Issues and Limitations

## Known Issues

### DAL with SYBASE on VAX with ADSP
The DAL with SYBASE on the VAX with ADSP shows 0 for the number of rows processed by the insert instead of 1.

### Macintosh-Specific Issues

#### 32-bit Addressing
If you don't turn off 32-bit addressing when using the EDA/SQL DAM on a Macintosh, `sys(131)` can return Error -9, Fatal error: Cannot initialize EDA/Link.

#### EDALINK.CFG File
On the Macintosh, if the EDALINK.CFG file does not exist in the Preferences folder inside the System Folder with System 7, or inside the System Folder with System 6, or if another application has this file open, `sys(131)` returns Error -7, Fatal error: Error connecting to server.

### DECnet for Windows
You must use server version 1.1 or greater and EDA/Link version 1.3 or greater when using DECnet for Windows and trying to communicate with a VAX/VMS machine. Omnis may hang or crash on a query with version 1.0 servers or earlier versions of EDA/Link.

## Limitations

### SQL Statement Support
SQL statements that you pass to the EDA/SQL DAM must conform to the dialect of SQL that EDA/SQL supports. The DAM will not pass through native SQL to the target databases.

### CREATE TABLE Statement
EDA/SQL does not accept the SQL statement `CREATE TABLE`, so you cannot use the `createnames()` function.

### Rdb DAM Unsupported Features

The Rdb DAM does not support the following features:

- Cursor commands: `Declare cursor`, `Open cursor`, `Set current cursor`, `Close cursor`, `Reset cursor`, `Prepare current cursor`, `Fetch` (other than next row)
- `Set SQL blob preferences` command
- `Autocommit` or `Set transaction mode` commands
- `Commit` or `Rollback current session` commands

### Commands with No Effect

The following Omnis commands do nothing when you use the EDA/SQL DAM:

- `Describe table` (Indexes)
- `Set batch size`

## System Functions

Two system functions have special behavior when you use EDA/SQL:

### sys(131)
This function returns the most recent EDA error code.

### sys(134)
The EDA/SQL DAM reports the number of rows in the current select table as the return from this function. For SQL commands that return no data, the DAM returns 0 from this function. Some commands that do return data also set `sys(134)` to 0.