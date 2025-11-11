Format Detail
A detail is an object
contained within a format
object.  For example,
window objects have a set
of foreground and
background objects, all of
which are details of the
window.  There are
several kinds of format
details:  window details,
report details, report
section details, and
background details, as the
above figure shows.

Format Detail

$align
$backcolor
$backpattern
$desgroup
$deslock
$font
$fontsize

$fontstyle
$forecolor
$height
$left
$linestyle
$pixheight
$text
$width

Report Section Detail

$sectiontype
$startmode

$startspacing

Report Detail

Window Detail

Background Detail

$calculated
$fieldname
$fontextra

$lineno
$nolineifempty
$visible

$background

$active
$bordercolor
$calculated
$display
$drag
$drop
$edgefloat
$effect

$enabled
$fieldname
$local
$order
$proc
$textcolor
$top
$visible

All format details share some common attributes, most of which you set through the Arrange and Text
menus or through drawing in design windows:
q Alignment or justification (left, right, center, none) of the detail ($align)
q Background color and pattern ($backcolor, $backpattern)
q Identifier of the head object of the group of which this detail is a part, if any ($desgroup)
q Whether you have locked the detail into position in design mode ($deslock)
q The font, font size, and font style of text in the detail ($font, $fontsize, $fontstyle) and the text itself

($text)

q The foreground color of the detail ($forecolor)
q The height and width of the detail ($height, $width) in lines or pixels, depending on the type of object,

and the height in pixels ($pixheight)

(cid:73)(cid:32) $height can be a negative number representing the number of lines of text the object has

(-1, for example, means a single-line entry field or pushbutton) or a positive number
representing the height in pixels.  $pixheight represents the height in pixels for any object,
regardless of whether $height is negative.
q The position of the left edge of the detail ($left)
q The line style of the detail border ($linestyle)

