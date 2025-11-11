# Close print file

Closes the current print file after data has been written to it.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Close print file
```

This command closes the current print file and is used after the data has been written to the file. If the file is left open, subsequent data printed to the file is added to the end of the earlier data.

## Examples

```omnis
Send to file
Set print file name {MyText}
Set report name MyReport
Print report
Close print file
```