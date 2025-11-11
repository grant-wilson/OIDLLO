# Create data file

Creates and opens a new, empty single-segment data file, which becomes the current data file.

**Platform:** All

**Parameters:**
- **Do not close other data:** Optional flag to keep other data files open
- **Data file name:** Path name of the file to be created
- **Internal name:** Internal name of the new data file when opened (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Create data file [(Do not close other data)]
{data-file-name [/internal-name]}
```

## Description

This command creates and opens a new, empty single-segment data file. The path name of the file to be created and the internal name of the data file when opened can be specified.

The `Do not close other data` option allows you to have multiple open data files simultaneously. If this option is not specified, all open data files are closed, even if the command fails.

If the disk file with the specified path name cannot be created and opened, the flag is cleared. Otherwise, the flag is set when the data file is successfully created and opened.

> **Warning:** If the path name refers to an existing data file, all segments for that data file are deleted before the new file is created. If the data file was open, it is closed and deleted, and a new empty data file is then reopened.