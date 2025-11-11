# Test for menu line checked

Tests whether a specified menu line is checked on the menu bar.

**Platform:** All

**Parameters:** Number or name/number (of menu line)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Test for menu line checked [menu-name/]number [{procedure-name}]
```

This command tests whether the specified menu line is checked. The flag is set if the specified menu line is checked and cleared if the line is not checked. The flag is always cleared if the menu is not on the menu bar. A checked line is shown as a small check mark against the line when the menu is pulled down.

When the command is entered in the procedure editor, the parameters box provides a list of all the menu formats. Double-clicking on the required menu format name displays a list of all its menu lines from which the parameter can be chosen.

Menu lines can be checked using the `Check menu line` command. `Uncheck menu line` removes the check.

## Examples

```omnis
Test for menu line checked MREPORTS/5 {Show help}
If flag true
    Uncheck menu line MREPORTS/5 {Show help}
Else
    Check menu line MREPORTS/5 {Show help}
End If
```

## See also

- Check menu line
- Uncheck menu line