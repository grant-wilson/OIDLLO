# Send to printer

This command sends the report to the current printer.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Send to printer
```

The printer can be chosen using the `Select printer` command. If `Send to printer` is used in a reversible command block, the command is reversed when the procedure containing the block terminates, that is, the report destination reverts to its former setting.

## Example

```omnis
Set report name MyOrder
Send to printer
Print report
```