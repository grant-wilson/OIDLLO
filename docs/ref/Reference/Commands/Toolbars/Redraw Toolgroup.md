# Redraw Toolgroup

Redraws the toolgroup associated with the specified menu or window format. You can redraw droplists only.

**Platform:** All

**Parameters:** Format name (a menu or window only)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Redraw Toolgroup [(Droplists only)] {format-name}
```

## Detailed Description

This command redraws the toolgroup associated with the specified menu or window format. The redraw operation is limited to droplists only.

## Examples

```omnis
Show Toolbar {kTopToolbar}
Install Toolgroup {MyFileMenu}
; do something
Redraw Toolgroup (Droplists only) {MyFileMenu}
```