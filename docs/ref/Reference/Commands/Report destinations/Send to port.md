# Send to port

This command directs the report output to the currently selected port. The report is sent as a stream of text with the appropriate line terminators. The port is selected with the `Set port name` command.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Send to port
```

## Description

The `Send to port` command routes report output to the currently selected port as a stream of text with appropriate line terminators. You must first select the port using the `Set port name` command before using this command.

## Examples

```omnis
Send to port
; Windows version use:
Set port name {Com2:}
; Set port name {2 (Printer port)} for Mac
Set port parameters {9600,n,7,0}
Print report
```