# Clear selected files

Clears the current record buffer of specified files in a multi-user environment.

**Platform:** All

**Parameters:** List of files (optional)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Clear selected files [{file1[,file2]...}]
```

## Description

This command clears the current record buffer of the specified files. The command is particularly useful in a multi-user system where it may be necessary to remove only certain files so that they are not locked.

In the procedure editor, a list of files is displayed. You can Ctrl/Cmnd-click on the file names to select multiple names. If no file name or file list is specified, then the command does nothing.

## Examples

```omnis
Perform SQL {Select * from T1,T2,T3}
If flag true
   Map fields to host F1,F2,F3
   Fetch next row
   If flag false
      Clear selected files {F1,F2,F3}
   End If
   Redraw windows
End If
```