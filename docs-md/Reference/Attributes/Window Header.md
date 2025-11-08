Window Header
Notation

[$root.$libs.LIBRARYNAME.]
$windows.WINDOWNAME.$head.Attribute

Attribute

a window format header attribute

A window header stores the complete definition of a window: the window title, its size and position,
whether it has a close box, and so on. Attributes that return a measurement are normally in pixels.

Attribute
$title
$top
$left
$height
$width
$style
$closebox
$growbox
$zoombox
$minimizebox
$horzscroll
$vertscroll
$showcommands
$clickbehind

Can assign Description
window title
position of the top edge of the window
position of the left edge of the window
height of the window in pixels
width of the window in pixels
window style: kTitle, kDialog, kSimple, kNoframe, or kPalette
true if the window has a close box (Mac) or Control-menu box (Windows)
true if the window has a grow box (Mac) or grow border (Windows)
true if the window has a zoom box (Mac) or maximize box (Windows)
true if the window has a minimize box
true if the window has a horizontal scroll bar
true if the window has a vertical scroll bar
true if the window has show commands menu enabled
true if the window allows clicks behind

YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES

$keepclicks
$enablemenu
$bringinfront
$backcolor

$backpattern
$showgrid
$aligntogrid
$sizetogrid
$horzgrid
$vertgrid
$defaultsizes
$proc
$showtitle
$modelessdata
$startfield

YES
YES
YES
YES

YES
YES
YES
YES
YES
YES
YES
NO
YES
YES
YES

true if the window has keep bring to front clicks enabled
true if the window has enable menu bar enabled
true if the window has bring in front of palettes enabled
background color of the object/window: number between 1 and 16
corresponding to the color table entry or one of the color constants
background pattern of the object/window: number between 1 and 16
true if show grid is enabled
true if align to grid is enabled
true if size to grid is enabled
horizontal grid size
vertical grid size
true if use default sizes is enabled
procedure containing the object (may be empty)
show window title option for palette and dialog windows
true if modeless enter data is enabled
first enterable field of the window

