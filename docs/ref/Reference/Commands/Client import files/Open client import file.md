# Open client import file

Opens a client-side import file for receiving data from SQL queries.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Open client import file
```

This command opens the import file specified with the `Set client import file name` command. If the file already exists, Omnis will open it and move to the end of the file where the incoming data will be appended. However, if the file does not already exist, Omnis will create and open it. This allows you to have an import file that is repeatedly added to until you are ready to import its entire contents. By preceding the `Open client import file` command with a `Delete client import file {file-name}` command, you can be guaranteed to have an empty file for the next SQL transaction.

## Examples

```omnis
Set client import file name {VAX_FILE.TXT}
Begin SQL script
SQL: Select Name, Title from Authors
End SQL script
Execute SQL script
If flag true
    Open client import file
    If flag true
        Retrieve rows to file
    Else
        OK message {couldn't open file for import}
    End If
Else
    OK message {error selecting rows from server}
End If
```

## See also

- `Set client import file name`
- `Delete client import file`
- `Retrieve rows to file`