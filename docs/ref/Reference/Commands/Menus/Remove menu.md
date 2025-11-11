# Remove menu

Removes a specified menu from the menu bar.

**Platform:** All

**Parameters:** Menu name

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Remove menu menu-name
```

This command removes the specified menu from the menu bar and sets the flag. The menu to be specified is chosen from a list containing the standard built-in menus `*File`, `*Edit`, `*Design`, `*Utilities`, `*Commands`, and so on, and any existing user-defined menus in the library.

If the command is used to remove a menu which has previously been installed in place of an Edit or File menu, via the `Replace standard Edit/File menu` command, then the previously replaced standard Edit or File menu is restored.

If `Remove menu` is in a reversible command block, the menu is re-installed when the procedure containing the block of reversible commands finishes.

## Examples

```omnis
Begin reversible block
Remove menu STARTUP

End reversible block
OK message {STARTUP is now removed}
; ...
; When procedure terminates, the menu returns
```