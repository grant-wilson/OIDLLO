# End import

Ends the import of data without closing the port, DDE channel, or file through which data is being imported.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
End import
```

This command ends the import of data without closing the port, DDE channel, or file through which data is being imported. Use `End import` when you need to terminate the import process while keeping the data source connection open for subsequent operations.

## Example

```omnis
Prepare for import from file {Sylk}
While flag true
    Prepare for insert
    Import data
    Update files if flag set
End While
End import
```

**See also:** Close port