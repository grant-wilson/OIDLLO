# Enable menu line

Enables a specified menu line that was previously disabled.

**Platform:** All

**Parameters:** Number or name/number (of menu line)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Enable menu line [menu-name/]number [{procedure-name}]
```

## Description

This command enables the specified menu line. It reverses the `Disable menu line` command. However, a line cannot be enabled if it has been disabled because the user has no access to it or if there is no current record.

As a special case, enabling line 0 of a menu reverses a `Disable menu line MENUNAME/0` command, which disables the whole menu. 

The command clears the flag if the menu is not installed or if the line cannot be enabled.

## Examples

```omnis
Test for menu installed {STARTUP}
If flag true
  Enable menu line STARTUP/1 {Delete entries}
End If
```