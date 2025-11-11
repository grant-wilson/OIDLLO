# Notation with Formats

## Clearing Table Exceptions

```omnis
Calculate #1 as table1.$tabrobjs.$clearexceptions
```

## Using Notation with Formats in Library File

### Checking Window Format Size

This example checks the size of a window format before allowing it to be duplicated. The `$disksize` attribute can be used for any format.

```omnis
If $windows.WindowMain.$disksize>5000
   OK message {WindowMain occupies too much disk space to duplicate}
Else
   Duplicate format {WindowMain/WinCopy}
End If
```

### Renaming a Report Format

This example renames the report format "Report1" to "Report2".

```omnis
If $reports.Report1.$name.$assign('Report2')
   Ok message {Report renamed}
Else
   Ok message {Can't rename report}
End If
```