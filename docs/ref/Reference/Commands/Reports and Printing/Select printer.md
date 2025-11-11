# Select printer

Prompts the end-user to select a printer from the available printer drivers.

**Platform:** All

**Parameters:** Printer name (Windows only)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Select printer {printer-name}
```

## Description

This command prompts the end-user to select a printer. When running under Windows, this command displays a list of all installed printer drivers from which the required printer can be chosen. The flag is set when the printer is selected.

On the Macintosh, when the printer name is not specified, the Chooser is opened. However, procedure execution does not pause while the user makes a choice from the available printers, so the flag cannot be tested reliably in this context.

The function `sys(101)` returns the name of the current printer.

## Examples

```omnis
; Windows version
Select printer {POSTSCRIPT Printer}
If flag true
    Prompt for report
    Prompt for destination
    If flag true
        Print report
    End If
End If
```

## See also

- `Prompt for destination`