# Uncheck menu line

Removes the check mark from a specified menu line.

**Platform:** All

**Parameters:** Number or name/number (of menu line)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Uncheck menu line [menu-name/]number [{procedure-name}]
```

This command removes the check mark on the specified menu line. No action is taken if there is no check mark or the menu is not on the menu bar. This command is reversed if used as part of a reversible command block, that is, the line is checked again.

## Examples

```omnis
; Test for menu line checked STARTUP/6 {Help on}
If flag true
    Uncheck menu line STARTUP/6 {Help on}
    Calculate HELP as 0
Else
    Check menu line STARTUP/6 {Help on}
    Calculate HELP as 1
End If
```

## See also

- `Check menu line`