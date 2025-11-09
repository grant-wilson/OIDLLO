# Remove Toolgroup

Removes the toolgroup associated with the specified menu or window format.

**Platform:** All

**Parameters:** Format name (a menu or window only)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Remove Toolgroup {format-name}
```

This command removes the toolgroup associated with the specified menu or window format.

## Examples

```omnis
Show Toolbar {kRightToolbar}
Install Toolgroup {MyEditMenu}
; do edits
Remove Toolgroup {MyEditMenu}
Hide Toolbar {kRightToolbar}
```