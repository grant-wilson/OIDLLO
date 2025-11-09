# Test for menu line enabled

Tests whether a specified menu line is enabled and sets the flag accordingly.

**Platform:** All

**Parameters:** Number or name/number (of menu line)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Test for menu line enabled [menu-name/]number [{procedure-name}]
```

This command tests whether a specified menu line is enabled. It sets the flag if the specified menu line is enabled.

When the command is entered in the procedure editor, the parameters box provides a list of all the menu formats. Double-clicking on the required menu format name displays a list of all its menu lines from which the parameter can be chosen.

This test may still return false if the current user has no access to the menu line or if the line is disabled because there is no current record, even after an `Enable menu line` command has been executed. The flag is cleared if the menu is not on the menu bar.

Menus can be disabled or enabled using the commands `Disable menu line` and `Enable menu line`.

## Examples

```omnis
Test for menu line enabled MREPORTS/5 {Show help}
If flag true
    Disable menu line MREPORTS/5 {Show help}
Else
    Enable menu line MREPORTS/5 {Show help}
End If
```