# Disable all menus

Disables all built-in Omnis menus currently installed on the menu bar, with the exception of the Edit and Design menus.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Disable all menus
```

This command disables all built-in Omnis menus currently installed on the menu bar with the exception of the Edit and Design menus. Omnis also disables any menus installed after the `Disable all menus` command is executed. The menu lines are outlined in gray and cannot be selected. The Apple, Help, and Application menus in Macintosh System 7 are unaffected.

The `Disable all menus` command should be used with care. It should be part of a reversible command block of an appropriate procedure; otherwise, if a `Quit all procedures` command is executed or if an error occurs, the computer may have to be switched off and the program restarted.

The command can be reversed with the `Enable all menus` command. User-defined windows with the attribute Enable menu bar turned off use a call to `Disable all menus` to prevent menu bar access.

**Examples:**

```omnis
Begin reversible block
Disable all menus
End reversible block
; do something
; menus are enabled when procedure ends
```