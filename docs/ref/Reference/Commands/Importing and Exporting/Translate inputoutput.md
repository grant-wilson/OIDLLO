# Translate input/output

Converts text between ANSI and ASCII character sets when importing or exporting/printing text in Windows environments.

**Platform:** Windows

**Parameters:** `Enabled` (optional)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```
Translate input/output [(Enabled)]
```

## Description

This command converts text between ANSI and ASCII when importing or exporting/printing text, when the `Enabled` option is checked. Windows applications such as Omnis use the ANSI character set which differs from the extended ASCII used by non-Windows DOS programs and DOS hardware. This can cause text containing accented and other special characters with ASCII values greater than 127 to be exported or printed incorrectly when the normal Windows drivers are bypassed.

When the `Enabled` option is turned on, text exported or printed to port, clipboard, file or TTY printer is converted from ANSI to extended ASCII. Conversely, imported text is converted from ASCII to ANSI. The command has no effect when printing using the standard Windows printer drivers except for the Generic TTY driver.

## Examples

```omnis
Send to file
Set print file name {OUT.TXT}
Translate input/output (Enabled)
Print report
Translate input/output
; Turns off the translation since Enabled is not checked
```