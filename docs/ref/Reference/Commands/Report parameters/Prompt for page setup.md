# Prompt for page setup

Displays the Printer page setup dialog box, allowing you to configure page size, orientation, and printer effects before printing a report.

**Platform:** macOS

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Prompt for page setup
```

## Description

This command displays the Printer page setup dialog box on macOS. The dialog allows the page size, orientation, and printer effects to be configured before a report is printed. 

The flag is set if the dialog is closed by clicking OK. Clicking Cancel clears the flag and leaves the page parameters unchanged.

## Examples

```omnis
; Note command is for Mac only
Prompt for page setup
If flag true
    Print report
End If
; You will need to repeat the Prompt
; to reset the page setup to its former values
```