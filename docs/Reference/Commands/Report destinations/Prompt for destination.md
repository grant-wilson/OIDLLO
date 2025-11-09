# Prompt for destination

This command displays the Set report destination window so the end-user can select the destination for the report.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Prompt for destination
```

## Description

This command displays the Set report destination window, allowing the end-user to select the destination for the report. The following destinations can be chosen: printer, screen, page preview, file, port, clipboard, or publish/DDE channel.

If the command is part of a reversible block, the destination reverts to its former identity when the procedure terminates. If the user selects the Cancel button on the dialog, the flag is cleared.

## Examples

```omnis
Set report name Orders
Prompt for destination
If flag true
   Print report
End If
```