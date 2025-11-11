# Rdb DAM Documentation

## File Path Notation

When using VMS file paths with double braces, the Rdb DAM automatically converts them by removing one set of braces before sending the statement to the server.

For example:

```omnis
ATTACH 'FILENAME SYS$COMMON:[[SYSHLP.EXAMPLES.RDBVMS]PERSONNEL'
```

is sent to the server as:

```omnis
ATTACH 'FILENAME SYS$COMMON:[SYSHLP.EXAMPLES.RDBVMS]PERSONNEL'
```

Although you must do this with every DAM, the Rdb Module requires you to enter more braces than other DAMs because VMS uses braces in its file path notation.

## Statement Execution

The Rdb DAM can execute any dynamically executable statement. See Chapter 2 (Table 2-9) of the VAX Rdb/VMS SQL Reference Manual for a list of dynamically executable statements.

## Data Type Conversion

The Rdb DAM can convert between Omnis datetime fields and Rdb date columns during inserts and updates. It cannot convert other types of Omnis fields to Rdb date columns.

## Error Messages

Rdb error handling covers several areas: DAM interface errors, Rdb DAM errors, SQL/Services errors, and Rdb errors.

- If you use a SQL command before starting a DAM and logging in, Omnis sets the flag to false, but the error code from `sys(131)` is zero. There will be no error messages (or OK) in `sys(132)`. This is not specific to the Rdb DAM but is a result of how Omnis handles the DAMs.

- The DAM returns only one error code itself, `-1`. The DAM DLL embeds error messages, but in order to minimize any conflict with errors returned by Rdb or SQL/Services, these errors return an error code of `-1`.