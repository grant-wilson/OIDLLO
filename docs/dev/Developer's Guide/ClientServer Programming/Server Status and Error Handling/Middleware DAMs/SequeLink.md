# ODBC DAM Limitations

- `Set batch size` does nothing for the ODBC DAM
- You cannot issue DDL statements within a block with several SQL statements
- ODBC does not support any extended ORACLE cursor operations

# SequeLink DAM Limitations

## Unsupported Commands and Data Types

- The SequeLink DAM does not support the `Describe results` command
- The SequeLink DAM does not support large binary fields or pictures
- Character strings with embedded carriage returns (ASCII 0x0D) do not return correctly when you select them; this is an Omnis problem

## Connection Issues

### INGRES Server Compatibility

When connecting to an INGRES server, the `createnames()` function fails to handle the following Omnis field types:
- Picture
- Binary
- List
- Item reference
- Character or national 2100 fields

### ORACLE and SequeLink Coexistence

If you have an ORACLE server coexisting with a SequeLink server and your client sets up both systems, you need to configure your path correctly to avoid a conflict between the ORACLE and SequeLink versions of the file `MSOCKLIB.DLL`. ORACLE has this in the `ORAWIN\BIN` directory, while SequeLink puts it in the `WINDOWS` directory.

## Map Fields to Host Requirement

Before you can issue any statement through the SequeLink DAM, you need to tell SequeLink the number of fields in the result set, even if there are no fields at all. To do this, you use the `Map fields to host` command, which takes the Omnis fields into which you are retrieving data as parameters (or no parameters at all for statements that do not retrieve data). This mandatory restriction on SequeLink exists to improve performance in the DAM. In the compatibility DAM (version 2 DAM), you can often get away with not using `Map fields to host`; see the section on compatibility DAMs near the beginning of the chapter.

For example, the following code drops a table:

```omnis
Map fields to host
Perform SQL { DROP TABLE [SQL_TABLE] }
```

## Rdb Limitations

SequeLink with Rdb over DecNet does not support the `/N` modifier for `createnames()`.