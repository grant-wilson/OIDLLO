# Replace standard Edit menu

Replaces the standard built-in Edit menu in the menu bar with a user-defined menu.

**Platform:** All

**Parameters:** Menu format name (must be user-defined)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Replace standard Edit menu [{menu-name}]
```

This command removes the standard built-in Edit menu from the menu bar and replaces it with the specified user-defined menu. The specified menu is chosen from a list which includes the user-defined menus for the current library and the standard Edit menu itself.

If no replacement menu name is specified, the Edit menu is reinstated to its default state.

## Examples

```omnis
Replace standard Edit menu {MY_EDIT1}
Set main file {FMAIN}
Prepare for insert
Enter data
Update files if flag set
; Now put system Edit menu back
Replace standard Edit menu
```