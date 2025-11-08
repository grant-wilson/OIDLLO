Create data file

Platform:
Parameters:

All

NO

Reversible:
¤ Do not close other data
Data file name
Internal name (of new data file)

Flag affected:

YES

Syntax:

Create data file [(Do not close other data)]
{data-file-name [/internal-name]}

This command creates and opens a new and empty, single segment data file, which becomes the "current"
data file. The path name of the file to be created and the internal name of the data file when it is opened,
can be specified.

The Do not close other data option can be specified so that you can have multiple open data files. If the Do
not close other data option is not specified, all open data files are closed, even if the command fails.

If the disk file with the specified path name cannot be created (and opened), the flag is cleared. Otherwise,
the flag is set if the data file is successfully created and opened.

(cid:83)(cid:32) If the path name is that for an existing data file, all segments for that data file are deleted
before the new file is created. If the data file was open, it is closed and deleted; a new and
empty data file is then reopened.

