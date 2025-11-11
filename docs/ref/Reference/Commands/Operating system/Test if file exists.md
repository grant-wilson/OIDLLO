# Test if file exists

Tests whether a specified file exists and can be opened in exclusive mode.

**Platform:** All

**Parameters:** File name (full file name and path)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```
Test if file exists {file-name}
```

This command tests that the specified file exists. The flag is set if the file exists and if it can be opened in exclusive mode. Otherwise, the flag is cleared. The `Test if file exists` command can be used to prevent the end-user from overwriting existing files with print files, and so on.

This command cannot be used to check for the existence of a data file if the data file is in use by another workstation. Use the `Open data file` command for this type of checking.

## Examples

```omnis
; For Windows...
Test if file exists {C:\WORK\OUTPUT1.TXT}
If flag false
    Set print file name {C:\WORK\OUTPUT1.TXT}
Else
    OK message {Overwriting file OUTPUT1.TXT}
    Set print file name {C:\WORK\OUTPUT1.TXT}
End If
```

```omnis
; or for Macintosh...
Test if file exists {HD80:Work:Output file1}
If flag false
    Set print file name {HD80:Work:Output file1}
Else
    OK message {Overwriting file Output file1}
    Set print file name {HD80:Work:Output file1}
End If
```