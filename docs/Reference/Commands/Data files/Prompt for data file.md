# Prompt for data file

This command prompts the end-user to enter the name of a data file through a dialog box that allows them to choose a data file.

**Platform:** All

**Parameters:** Do not close other data (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Prompt for data file [(Do not close other data)] {internal-name}
```

## Description

When executed, this command displays a dialog box that allows the end-user to select a data file. If the selected file cannot be opened, an error message "Unable to find data file" is generated. The user is then forced to select another file name or click Cancel. 

If the user selects Cancel, the flag is cleared and the original data file remains selected.

The selected file is opened in shared mode unless the volume does not support record locking.

### Do not close other data Option

If the **Do not close other data** option is selected, the existing open data files remain open. In this case, the new data file becomes the "current" data file and this becomes the default data file for file formats which have not been associated with a particular data file using the `Set default data file` command. 

If the **Do not close other data** option is not specified, all other open data files are closed even if the command fails.

If an attempt is made to open a data file which is already open, that data file is closed and reopened.

## Examples

```omnis
Test if file exists {ORDERS.DF1}
If flag true
    Open data file {ORDERS.DF1}
Else
    Prompt for data file
    If flag false
        Quit procedure
    End If
End If
```

## See also

Open data file, Set default data file, Set current data file