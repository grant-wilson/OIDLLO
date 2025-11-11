# Show Toolbar

Opens a specified toolbar (top, bottom, left, or right) into which toolgroups may be installed.

**Platform:** All

**Parameters:**
- `Show text` - Optional parameter to display text labels beneath toolbar buttons
- `toolbar-name` - A constant specifying which toolbar to show: `kTopToolbar`, `kBottomToolbar`, `kLeftToolbar`, or `kRightToolbar`

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Show Toolbar [(Show text)] toolbar-name
```

This command opens the top, bottom, left, or right toolbar into which toolgroups may be installed. The toolbar is specified using one of the toolbar constants: `kTopToolbar`, `kBottomToolbar`, `kLeftToolbar`, or `kRightToolbar`.

When a toolgroup is created, each control may have a text label. For example, a Print button may have the word "Print" associated with it. The `Show text` option allows these text labels to be shown beneath the buttons.

## Examples

```omnis
Show Toolbar {kTopToolbar}
Install Toolgroup {MDESK}
; Toolgroup installed onto Top toolbar
```