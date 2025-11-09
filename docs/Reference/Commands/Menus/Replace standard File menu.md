# Replace standard File menu

This command removes the standard built-in File menu from the menu bar and replaces it with a user-defined menu.

**Platform:** All

**Parameters:** Menu format name (must be user-defined)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Replace standard File menu [{menu-name}]
```

The specified menu is chosen from a list which includes the user-defined menus for the current library and the standard File menu itself.

If no replacement menu name is specified, the File menu is reinstated.

## Examples

```omnis
Replace standard File menu {MY_FILE1}
Set main file {FMAIN}
Prepare for insert
Enter data
Update files if flag set
; Now put system File menu back
Replace standard File menu
```