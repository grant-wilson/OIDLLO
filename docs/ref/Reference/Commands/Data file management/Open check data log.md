# Open check data log

Opens the check data log window for managing data file problems.

**Platform:** All

**Parameters:**
- `Do not wait for user` (optional): When specified, execution continues immediately to the next command

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Open check data log [(Do not wait for user)]
```

This command opens the check data log window. If the `Do not wait for user` option is specified, execution continues with the next command. Otherwise, execution stops until the user has closed the log.

The check data log is used to manage problems encountered in a data file after the `Check data` command is run. The data log window allows you to repair any problems listed in the window, print the contents of the log, or clear the log.

**See also:** Check data, Close check data log