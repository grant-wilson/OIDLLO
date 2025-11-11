# Update data dictionary

This command updates the data dictionary for specified file(s). The data dictionary is a copy of the file format field definitions stored in the data file. This command allows you to write minor file format changes to the data dictionary without requiring data reorganization, such as adding new fields, altering field names, or altering field lengths.

**Platform:** All

**Parameters:**
- `Test only` - Tests whether the data dictionary needs updating without performing the update
- `file1[,file2]...` - File or list of files to update

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Update data dictionary [(Test only)] [{file1[,file2]...}]
```

## Description

The `Update data dictionary` command updates the data dictionary for the specified list of file formats. If no list of file formats is specified, all the files with slots in the current data file are updated.

If a specified file name does not include a data file name as part of the notation, the default data file for that file is assumed. If the file is closed or memory-only, the command does not execute and returns with the flag false.

If the `Test only` option is specified, no updating is actually carried out, and the flag is set if at least one file in the data dictionary needs updating.

Certain changes made to a file format (such as changes in indexes, field type changes, and changes in file connections) require data reorganization. In this case, using the `Update data dictionary` command to keep the file format and the data file "in step" will be inappropriate. The `Reorganize data` command allows you to test whether a data file needs reorganization as well as to reorganize it if necessary.

## Examples

```omnis
Reorganize data (Test only)
If flag false
    Update data dictionary
    ; This is used when only minor changes
    ; to file format(s) have been made
Else
    Yes/No message {Data needs reorganizing; do it?}
    If flag true
        Reorganize data
    End If
End If
```

## See also

- `Reorganize data`