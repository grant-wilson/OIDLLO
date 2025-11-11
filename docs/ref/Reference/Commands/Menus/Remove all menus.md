# Remove all menus

Removes all user-defined menus from the menu bar.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Remove all menus
```

This command removes all the user-defined menus from the menu bar, excluding the built-in Omnis menus, including the Design menu if it is installed. If `Remove all menus` is in a reversible command block, the menus are re-installed when the procedure which contains the block finishes.

## Examples

```omnis
Begin reversible block
Remove all menus
End reversible block
OK message {Menus are now removed}
; ...
; When procedure terminates, all menus return
```