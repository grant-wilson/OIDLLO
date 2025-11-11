# Redraw menus

This command redraws all user-defined menus. When executing a `Redraw menus` command, Omnis reevaluates any square-bracket notation contained in the menu titles and lines before redrawing the menu bar.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Redraw menus
```

## Examples

This example assumes that a menu uses `[#S5]` as its title:

```omnis
Parameter LNUM (Number 0 dp)
Calculate #S5 as pick(LNUM,'Purchases','Invoices')
Redraw menus
; If LNUM = 0, menu is called Purchases,
; otherwise it's called Invoices
```