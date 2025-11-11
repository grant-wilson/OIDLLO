# Transaction Error Handling

If an error occurs while issuing a `BEGIN TRANSACTION` SQL statement, the DAM reports an error and switches to automatic mode. Similarly, if the DAM fails to issue a `COMMIT` or `ROLLBACK` statement, it reports an error, and the DAM proceeds to start up the next transaction (or does nothing, if leaving generic transaction mode).

# Empty Result Sets

You can end up with a select table with no rows in it, or a select table with no rows or columns. Because these empty sets can be a nuisance in multiple-table situations, the server-specific keyword `<SKIPEMPTYSETS>` lets you skip over these.

> **Note:** Even after statements that produce no results, such as insert and update, the SQL Server DAM cannot verify whether there are select tables until you issue at least one `Fetch` or `Build list` command. This is why `sys(138)` is 1 even after such a statement.

# Middleware DAMs

## DAL

### Connection Configuration

When connecting to DAL, you use the `Set hostname` command to specify the server as defined in the hosts file.

The server name is case sensitive, so be sure it is correct. You may find that always using lowercase letters for names reduces the number of setup problems.

If using AppleTalk or ADSP to a VAX, check that you see the VAX in the Chooser's list of zones. If you can't, check the zone information in the VAX AppleTalk setup.

### CREATE TABLE Support

Some versions of DAL do not support the `CREATE TABLE` statement, and you should not attempt it without experimentation. The Pacer DAL connections to Sybase in versions 1.3.2.14 and earlier exhibit this behavior.

### Function Limitations

After an `INSERT` or `UPDATE`, the `sys(134)` function returns 0 rows processed no matter how many rows you insert or update.

The `Describe table (Indexes)` command is not valid for DAL because DAL does not provide any index functions, so you cannot get index information with DAL.

### Unsupported Commands

The DAL DAM does not support the following cursor commands:
- `Declare cursor`
- `Open cursor`
- `Set current cursor`
- `Close cursor`
- `Reset cursor`
- `Prepare current cursor`
- `Execute current cursor`
- `Fetch` (other than next row)

The DAL DAM does not support `Set SQL blob preferences`.

### Data Type Issues

Some DAL servers close a SYBASE session if you select SmallDatetime, Real, or SmallMoney data types. You will get a message about unknown data types, then the DAL DAM will close SYBASE but will leave the DAM valid. To do anything more with SYBASE, you must reopen the database. You get the same unknown data types message from a `Describe database (Tables)` command. You also get incorrect information about tables from this command, which returns name, type, ordered, colcnt, rowcnt, parentcnt, childcnt, title, remarks, and owner.

DAL does not map numbers correctly. Floats have no decimal places, and the DAM defines integers as floats. The DAM ignores decimal points when you use `Make file format from table` and transfer data to Omnis.

DAL tries to make all SQL implementations equal and has restrictions on the type of data and Schema Definition Language (SDL) statements it will handle. For example, DAL handles Boolean data, but the target DBMS may or may not handle this data type.

### Date Handling

DAL returns dates as character strings. The DAL DAM cannot distinguish a date character string from a name character string, for instance. DAL also assumes that dates are in US format, month-day-year. To avoid problems, set the date formats in Omnis (`#FD` and `#FDT`) to be US format.

### Autocommit Issues

If autocommit is on, you may have problems opening the DBMS and database from DAL. With autocommit ON, each `Execute SQL script` command considers the contents of the SQL buffer a complete transaction and will try to commit the statement.

If you execute the open dbms and open database as separate commands, the attempt will fail. To correct this, execute the commands with one `Execute SQL script` command, as in the following connection to INGRES:

```omnis
Begin SQL script
SQL: open ingres dbms;
SQL: open ingres database "daldemo";
End SQL script
Execute SQL script
```

### Known Issues

`Sys134` (number of rows processed) is incorrect after inserts and updates.