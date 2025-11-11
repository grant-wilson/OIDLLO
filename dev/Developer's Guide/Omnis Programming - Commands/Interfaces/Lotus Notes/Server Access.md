# Server Access

The `NSF Open file` command can be used to open any database normally available to the user. To determine the correct path for the file, open the file in Notes and use the **Synopsis...** option to read the path to that database.

The command `NSF Make server path` returns to Omnis the best path to a given server and NSF file.

In order to access a database that is on a server through an API program, the user must have access to the server itself. Otherwise, Notes returns an error when you try to open the database. The open command returns integer values 0, 1, and 2:

- `0` means error
- `1` indicates that the file is already open and is now the current file
- `2` indicates that the file is open for the first time

## Example

```omnis
NSF Make server path ('LANSERVE','Specs') with return value NPATH

NSF Open Notes file (NPATH) with return value #F

If flag false
    Ok message {error opening note file. Specs}
End if

NSF Make Note ('SimpleDataForm') with return value Note_ID

If not(Note_ID)
    ;Error
End if

NSF Map fields ('DataList')

NSF Add Fields (Note_ID,'Commit') with return value #F

If flag false
    Ok message {Error adding fields to Note}
End if

Redraw windows (All windows)

OK message {Made [Note_ID]}
```