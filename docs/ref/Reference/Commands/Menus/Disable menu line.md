# Disable menu line

Disables a specified menu line, making it grayed out and unselectable.

**Platform:** All

**Parameters:** Number or name/number (of menu line)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Disable menu line [menu-name/]number [{procedure-name}]
```

This command disables the specified menu line; the line becomes grayed out and cannot be selected. It is likely to be used as part of a reversible command block or in a procedure where access to a particular menu command or menu is not desirable.

Disabling line zero of a menu (the menu title) disables the whole menu. `Disable menu line` can be reversed with the `Enable menu line` command or, if the command is used in a reversible block, when the procedure finishes. The command does nothing if the menu is not installed.

## Examples

```omnis
Begin reversible block
  Test for menu installed {STARTUP}
  If flag true
    Disable menu line STARTUP/1 {Delete entries}
  End If
  Call procedure PROCESS/10
End reversible block
```