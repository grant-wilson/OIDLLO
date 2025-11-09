# Window Header

## Notation

```omnis
[$root.$libs.LIBRARYNAME.]$windows.WINDOWNAME.$head.Attribute
```

A window header attribute that stores the complete definition of a window, including the window title, its size and position, whether it has a close box, and other window properties. Attributes that return measurements are normally in pixels.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$title` | YES | Window title |
| `$top` | YES | Position of the top edge of the window |
| `$left` | YES | Position of the left edge of the window |
| `$height` | YES | Height of the window in pixels |
| `$width` | YES | Width of the window in pixels |
| `$style` | YES | Window style: kTitle, kDialog, kSimple, kNoframe, or kPalette |
| `$closebox` | YES | True if the window has a close box (Mac) or Control-menu box (Windows) |
| `$growbox` | YES | True if the window has a grow box (Mac) or grow border (Windows) |
| `$zoombox` | YES | True if the window has a zoom box (Mac) or maximize box (Windows) |
| `$minimizebox` | YES | True if the window has a minimize box |
| `$horzscroll` | YES | True if the window has a horizontal scroll bar |
| `$vertscroll` | YES | True if the window has a vertical scroll bar |
| `$showcommands` | YES | True if the window has show commands menu enabled |
| `$clickbehind` | YES | True if the window allows clicks behind |
| `$keepclicks` | YES | True if the window has keep bring to front clicks enabled |
| `$enablemenu` | YES | True if the window has enable menu bar enabled |
| `$bringinfront` | YES | True if the window has bring in front of palettes enabled |
| `$backcolor` | YES | Background color of the object/window: number between 1 and 16 corresponding to the color table entry or one of the color constants |
| `$backpattern` | YES | Background pattern of the object/window: number between 1 and 16 |
| `$showgrid` | YES | True if show grid is enabled |
| `$aligntogrid` | YES | True if align to grid is enabled |
| `$sizetogrid` | YES | True if size to grid is enabled |
| `$horzgrid` | YES | Horizontal grid size |
| `$vertgrid` | YES | Vertical grid size |
| `$defaultsizes` | YES | True if use default sizes is enabled |
| `$proc` | NO | Procedure containing the object (may be empty) |
| `$showtitle` | YES | Show window title option for palette and dialog windows |
| `$modelessdata` | YES | True if modeless enter data is enabled |
| `$startfield` | YES | First enterable field of the window |