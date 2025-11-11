# Install Toolgroup

Installs a toolgroup associated with a menu or window format into a specified toolbar.

**Platform:** All

**Parameters:**
- `format-name` - The name of a menu or window format
- `toolbar-name` - A toolbar constant (optional)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Install Toolgroup {format-name[/toolbar-name]}
```

This command installs the toolgroup associated with the specified menu or window format into the specified toolbar. The toolbar is specified using one of the toolbar constants: `kTopToolbar`, `kBottomToolbar`, `kLeftToolbar`, or `kRightToolbar`. If a toolbar is not specified, the toolgroup is installed into the current toolbar. Many toolgroups can be installed onto the same toolbar.

## Examples

```omnis
Show Toolbar {kTopToolbar}
Show Toolbar {kLeftToolbar}
Install Toolgroup {MyFileMenu}
Install Toolgroup {MyEditMenu}
Install Toolgroup {MyUtils/kTopToolbar}
```