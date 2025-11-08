Open Window
Notation

[$root.]$winds.WINDOWNAME.Attribute

Attribute

an open window attribute

An open window displays the definition of the window in a window.  The open window is the runtime
version of the window in your library.  The $winds group containing all the open windows is an attribute of
$root and not the current library.

Changing an attribute of an open window does not change the window format stored in the library unless
you issue the Store window command followed by the Save format command. Otherwise, you lose any
changes when you close the window. The same applies to open window objects.

You can see but not change some attributes of an open window. For example, you cannot assign a vertical
scroll bar to an open window; you can only test the $vertscroll attribute to see if the window has one.

Attribute
$name
$format
$title
$top
$left
$height
$width
$style

Can assign Description

NO
NO
YES
YES
YES
YES
YES
NO

name of the object
format containing the object (may be empty)
window title
position of the top edge of the window
position of the lefthand edge of the window
height of the window in pixels
width of the window in pixels
window style: kTitle, kDialog, kSimple, kNoframe, or kPalette

$showtitle
$closebox
$growbox
$zoombox
$minimizebox
$horzscroll
$vertscroll
$backcolor

$backpattern
$controlproc
$objs
$bobjs
$formatdata
$drop

$minimized
$hsplitbar
$vsplitbar
$hscroll
$vscroll
$startfield

NO
NO
NO
NO
NO
NO
NO
YES

YES
YES
NO
NO
NO
YES

YES
YES
YES
YES
YES
YES

show window title option for palette and dialog windows
true if the window has a close box (Mac) or Control-menu box (Windows)
true if the window has a grow box (Mac) or grow border (Windows)
true if the window has a zoom box (Mac) or maximize box (Windows)
true if the window has a minimize box
true if the window has a horizontal scroll bar
true if the window has a vertical scroll bar
background color of the window: number between 1 and 16 corresponding to
the color table entry or one of the color constants
background pattern of the window
control procedure
group of objects for the window
group of background objects for window
binary representation of the data for the window
drop mode of the object, one of the following constants: kNoDrop,
kDropEdit, kDropButton, kDropStdList, kDropPicture, kDropDroplists,
kDropPopMenu, kDropComboBox, kDropTable, kDropAll
true if window has been minimized
true if window has a horizontal splitbar
true if window has a vertical splitbar
horizontal top-left coordinate of visible background of open window
vertical top-left coordinate of visible background of open window
first enterable field of the window

You can add foreground and background objects using $add(type,top,left,height,width,invisible,disabled),
where type is one of the values of $objtype; the last two parameters are optional. For example:
Set reference REF to $libs.LIB1.$winds.MYWIND
Calculate REF2 as REF.$objs.$add(kPushbutton,10,40,20,100,kFalse,kFalse)
If not(REF2)

Ok message {New object was not inserted}

End if

