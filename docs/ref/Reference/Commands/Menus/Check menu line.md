# Check menu line

This command places a check mark on the specified menu line to show that the option has been selected.

**Platform:** All

**Parameters:** Number or name/number (of menu line)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Check menu line [menu-name/]number [{procedure-name}]
```

The check mark can be removed with `Uncheck menu line`. If the check command is part of a reversible command block, the check mark is removed when the procedure finishes. Nothing happens if the menu is not installed on the menu bar.

If no menu name is specified, the relevant line of the current menu is checked (provided that the procedure is part of a menu format).

## Examples

The following procedure tests whether a line in the menu is checked and either checks or unchecks it accordingly:

```omnis
Test for menu line checked STARTUP/16 {A Line}
If flag true
   Uncheck menu line STARTUP/16 {A Line}
Else
   Check menu line STARTUP/16 {A Line}
End If
```