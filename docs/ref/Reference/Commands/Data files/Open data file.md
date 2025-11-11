# Open data file

Opens a specified data file and makes it the current data file.

**Platform:** All

**Parameters:**
- **Do not close other data:** Optional flag to keep other data files open
- **Data file name:** Name of the data file to open
- **Internal name:** Optional internal name to override the default

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Open data file [(Do not close other data)] {data-file-name[/internal-name]}
```

## Description

This command opens the specified data file and makes that file the "current" data file. It clears the flag if the data file cannot be found or cannot be opened. If the `Do not close other data` option is not specified, all existing data files are closed even if the command fails. Opening a data file which is already open will close and reopen that data file.

You can override the default internal name by specifying your own in the parameter for the command, for example:

```omnis
Open data file {Clients.df1/Names}
```

If an opened data file uses more than one segment, all segments are opened. The rules for finding the additional segments which form part of the data file are as follows: In Windows, the PATH and the paths given in the Omnis environment variable are searched. On the Macintosh, root directories of all mounted volumes are searched as well as the folders containing the first segment and the most recently opened library.

## Examples

```omnis
; example 1
Open data file {SALES.DF1/SALES}
If flag true
   Find first
   If flag true
      Open data file (Do not close other data) {PURCHASES.DF1/PURCHASES}
      If flag true
         Calculate PURCHASES.FIELD2 as SALES.FIELD1
         Prepare for insert with current values
         Enter data
         Update files if flag set
      End If
   End If
End If
```

```omnis
; example 2
; Transfer from data file 1 to data file 2
Open data file {F1.DF1/F1}
If flag true
   Set main file {ORDERS}
   Find first on ORDERNUM
   Repeat
      Prepare for insert with current values
      Open data file {F2.DF1/F2}
      If flag true
         Update files
      End If
      Open data file {F1.DF1/F1}
      Next on ORDERNUM
   Until flag false
End If
```

## See also

Set default data file, Set current data file