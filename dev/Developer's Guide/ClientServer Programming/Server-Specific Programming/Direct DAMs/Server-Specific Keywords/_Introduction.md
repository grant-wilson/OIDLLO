# Performance Optimization

Multi-row updates have to insert each `LIST OF BYTE VARYING` column once for each row. This can cause a large amount of network traffic, and you should therefore avoid doing this if possible. You should design the database to minimize the number of multi-row updates.

Larger segment sizes are generally faster. For example, inserting and selecting a list declared with segment size 65522 is generally twice as fast as the same operations on a list declared with segment size 512.

## Enhancing Performance

You can improve fetch performance by using the `Set batch size` command. This command reduces network overhead per fetch. For Rdb, batch size defaults to 1, the maximum batch size is 32,768, and the minimum is 0. Setting batch size to 0 is a special case specific to the Rdb DAM: it tells the Module to retrieve internally the greatest possible number of rows. You should use this option if you are fetching the entire result set before doing any processing on it.

# SQL Server

## Server-Specific Keywords

### DBCANCEL and DBCANQUERY

**Warning:** There is a known SYBASE problem with the DB-Library command `dbcancel()` that can cause the client to hang. Under certain circumstances, usually if the remains of the result set being returned by the server is small, then the client and the server can end up in a deadlock situation. Therefore, you should use the `<DBCANCEL>` or `<DBCANQUERY>` server-specific keywords only if you are certain that your select tables are large.

### SETPROGRAMNAME

The `sysprocess` table (in the master database) has a `program_name` column that stores a separate name for each connection to the server. The `<SETPROGRAMNAME>` server-specific keyword lets you put a name into this column for the current session that you can then use to distinguish multiple sessions.

The default name is the name of the library that first loaded the DAM. If you have already set this name with the keyword, you can restore the default value by calling the keyword with no parameter.

You must use this keyword after starting a session but before logging on to the server, because the value gets set at logon. Using the keyword after logon results in an error. The value persists across logons and logoffs, and `Reset current cursor` does not reset this value.

If the string passed to the keyword is too long, the DAM truncates it without reporting an error. The DAM stores this string internally in a thirty-character string; however, the `program_name` field on the SQL Server is shorter. Finally, the DAM allows spaces and eight-bit characters in this string and ignores spaces between the keyword and the first non-space character of the name.

### SKIPEMPTYSETS

The server-specific command `<SKIPEMPTYSETS>` lets you process multiple-select-table queries more effectively by letting you skip over any empty tables in the sequence of multiple tables.

Under certain circumstances, the Open Client software on the Macintosh and Windows report empty select tables to the DAM. The effect is to force you to issue one or more apparently useless `Fetch next row` commands to process these sets. Additionally, sometimes the Open Client software on the two platforms report empty select tables at different times. Here are two examples:

```omnis
Begin SQL Script
SQL: declare @example int
SQL: select @example = 5
SQL: select 42
End SQL Script
Execute SQL
Map fields to Host (F_Agents)
Fetch next row
OK Message {[#1]  [#F]}
Fetch next row
OK Message {[#1]  [#F]}
```

This example behaves identically on both platforms. The first OK message reports `#1` as 0 (`#1` holds the return code from the error handler, see below), and `#F` is `kFalse`, indicating that the DAM found the end of a select table. Note that this select table had no data in it. The second fetch sets `#1` to be 42, and `#F` is again `kFalse` since this is the end of the second select table. Another, more frequently encountered example is as follows:

```omnis
Perform SQL {create procedure example as declare @temp int select @int = 5}
Perform SQL {  exec example   select 42 }
Map fields to Host (#S1)
Fetch next row
OK Message {[#1]  [#F]}
Fetch next row
OK Message {[#1]  [#F]}
```

This example behaves differently on the two platforms. On the Macintosh, the effect is the same as the first example: the first fetch returns no data and indicates the end of a select table, while the second fetch returns the data. On Windows, however, the first fetch returns data, while the second returns no data because there are no more results to fetch.

The discrepancy between the platforms can become aggravating when dealing with complex stored procedures that have many selects that do not actually return select tables. Each select can, potentially, generate an empty select table. Sybase reports that for the System 10 DB-Library, both platforms will behave as the Macintosh does now. In the mean time, Blyth has added this server specific keyword to the DAMs to allow the programmer to force identical behavior on either platform.

The default setting for the parameter is `NO`, which means that the SQL Server DAM reports the select tables exactly as Open Client reports them. When this is called with the `YES` parameter, this causes the DAM to skip over all select tables that have no rows in them. The effect, for the developer, is that the empty tables do not exist.

The `NOCOLUMNS` parameter tells the DAM to skip only those select tables that have no columns and no rows of data. The examples above generate select tables that have no columns or rows. This query,

```omnis
SELECT * from sysobjects where 1 = 2
```

generates a select table with no rows and seventeen columns. There are times where being able to distinguish between sets without columns and with columns is useful.

**Note:** This setting affects only a single session, and you can toggle it on and off at any time after starting the DAM. Toggling it while fetching data sets may produce unexpected results due to the ordering of the operations within the DAM itself. When the session is logged off, this parameter is reset to `NO`. The `Reset session` command does not affect this setting.