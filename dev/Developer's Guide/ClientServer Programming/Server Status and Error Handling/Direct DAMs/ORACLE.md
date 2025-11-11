# Database-Specific Notes

## INFORMIX

### Cursor Management

- INFORMIX closes the cursor and deallocates it when you use the `Close cursor`, `Quit cursor`, or `Reset cursor` commands. You must use `Declare cursor` after any of these commands in order to reopen the cursor.

- INFORMIX closes all cursors when you commit or roll back a transaction.

### Unsupported Features

- INFORMIX does not support the `Set SQL blob preferences` command.

## Omnis SQL

### Version 3 Requirements

Version 3 Omnis SQL requires that you supply a host name using the `Set hostname` command.

The string you supply must contain the name of the Omnis data file, which must already exist. If you don't supply a host name, or if your host name is not the name of an existing data file, then you get the error "1201, file not found".

### Fetch Command Limitations

`Fetch first`, `Fetch next`, and `Fetch current row` are the only valid `Fetch` commands. `Fetch previous` and `Fetch last` are not valid for Omnis SQL.

## ORACLE

### Macintosh Configuration

On the Macintosh, if you encounter "ORACLE Settings file missing from the System Folder", copy the file from the ORACLE folder into your System Folder. **DO NOT** put it into your Omnis Extensions folder.