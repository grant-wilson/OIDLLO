# Replace standard Design menu

This command removes the standard built-in Design menu from the menu bar and replaces it with a user-defined menu. If no replacement menu name is specified, the Design menu is reinstated.

**Platform:** All

**Parameters:** Menu format name (must be user-defined)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Replace standard Design menu [{menu-name}]
```

The replacement menu will remain enabled even when commands such as `Disable all menus` are issued, or modal user-defined windows are opened. The only time the replacement menu will not remain enabled is when a report is printed to screen with the `Send to screen` command, and the check box option "Do not wait for user" is not checked (that is, Omnis is awaiting user input).

Note that the Design menu or its replacement menu can be disabled by using the `Disable menu line` command.

## Examples

```omnis
Replace standard Design menu {MYDESIGN}
```

Reinstate the Design menu:

```omnis
Replace standard Design menu
```