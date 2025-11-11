# Remove final menu

Removes the final user-defined menu from the menu bar, excluding the built-in Omnis menus.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Remove final menu
```

This command removes the final user-defined menu from the menu bar, excluding the built-in Omnis menus including the Design menu if it is installed. The "final" menu means the right-most menu installed on the menu bar, excluding the Help menu (in Windows only). 

If `Remove final menu` is in a reversible command block, the menu is re-installed when the procedure containing the block finishes.

## Examples

```omnis
Begin reversible block
Remove final menu
End reversible block
OK message {Menu is now removed}
; ...
; When procedure terminates, final menu returns
```