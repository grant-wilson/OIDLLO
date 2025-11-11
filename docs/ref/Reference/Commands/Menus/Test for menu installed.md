# Test for menu installed

Tests whether the specified menu is installed on the menu bar.

**Platform:** All

**Parameters:** Menu name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Test for menu installed {menu-name}
```

This command tests whether the specified menu is installed on the menu bar. The flag is set if the menu is on the menu bar and cleared if the menu is not, regardless of whether the menu is enabled or grayed out. This command does not apply to hierarchical and popup menus.

## Examples

```omnis
Test for menu installed {MREPORTS}
If flag true
   Call procedure MREPORTS/20 {Reports}
Else
   Install menu MREPORTS
   Call procedure MREPORTS/20 {Reports}
End If
```