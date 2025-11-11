# Hide Toolbar

This command closes either the top, bottom, left, or right toolbar.

**Platform:** All

**Parameters:** Toolbar name (a constant)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Hide Toolbar toolbar-name
```

The toolbar is specified using one of the toolbar constants: `kTopToolbar`, `kBottomToolbar`, `kLeftToolbar`, or `kRightToolbar`.

## Examples

```omnis
Show Toolbar {kLeftToolbar}
Install Toolgroup {MDESK}
; Toolgroup installed onto Left toolbar
```