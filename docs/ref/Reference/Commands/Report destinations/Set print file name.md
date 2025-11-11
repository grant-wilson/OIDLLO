# Set print file name

Specifies the print file name to which printed output is to be directed.

**Platform:** All

**Parameters:** File name (full path can be specified)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Set print file name {print-file-name}
```

This command specifies the print file name to which printed output is to be directed. The flag is set if the print file is successfully selected. 

If it is used in a reversible command block, the print file is closed when the procedure terminates.

Once the file name has been specified, the `Send to file` command directs the report output to the file. As each report is printed, its output is added to the end of the last report in the file.

## Examples

```omnis
; For Windows...
Set print file name {C:\work\output2.prn}
Send to file
Set report name r_addresses
Print report
; now for Macintosh...
Set print file name {HD80:Work:Output file2}
Send to file
Set report name r_addresses
Print report
```

## See also

`Send to file`