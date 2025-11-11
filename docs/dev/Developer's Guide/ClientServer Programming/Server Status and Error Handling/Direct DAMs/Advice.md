# Advice

## Windows Login Issues

If you have trouble logging on to ORACLE through Windows, make sure your `WIN.INI` file contains an `[Oracle]` section that has a line like `ORA_CONFIG=c:\WINDOWS\ORACLE.INI`. The `ORACLE.INI` file must exist in that location.

## Error String Limitations

If you connect to DB2 or SQL/DS through an ORACLE Gateway using the ORACLE DAM, there is a 70-character limit for error strings.

## Binary and Picture Field Limitations

You cannot receive binary and picture Omnis fields from PL/SQL programs on the Macintosh. Windows ORACLE limits you to fields <= 32768 bytes in length.

## Database Version Configuration

Make sure you are using the right `DBVERSION` if connecting to ORACLE version 6 (`ORACLE6`). If you don't, the DAM creates invalid data types for a version 6 system; it uses ORACLE7 types.

## Empty String Handling

If you insert an empty or zero-length string into an ORACLE column, ORACLE converts the empty string into a NULL value. When you retrieve it, Omnis will get a null, not an empty string.

## Fetch Command Support

The ORACLE DAM supports only the Fetch next row command, not any of the other Fetch commands.

## MSOCKLIB.DLL Conflict

If you have an ORACLE server coexisting with a SequeLink server and your client sets up both systems, you need to configure your path correctly to avoid a conflict between the ORACLE and SequeLink versions of the file `MSOCKLIB.DLL`. ORACLE has this in the `ORAWIN\BIN` directory, while SequeLink puts it in the `WINDOWS` directory.