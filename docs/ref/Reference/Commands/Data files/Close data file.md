# Close data file

Closes an open data file or all open data files in the current session.

**Platform:** All

**Parameters:** 
- `internal-name` (optional) - The internal name of the open data file to close. If omitted, all open data files are closed.

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Close data file [{internal-name}]
```

This command closes the open data file with the specified internal name, or closes all open data files if no name is specified. 

The command sets the flag if at least one data file is closed. It clears the flag and does nothing (that is, does not generate a runtime error) if the specified `internal-name` does not correspond to an open data file.