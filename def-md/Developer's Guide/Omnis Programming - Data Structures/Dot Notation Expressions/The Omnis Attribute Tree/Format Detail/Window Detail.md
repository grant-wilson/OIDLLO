Background Detail

The background detail has no additional attributes except the identifying one, $background, which you can
use to separate background and foreground objects in a list of window or report details.

Window Detail

Window details are the foreground objects in windows,
such as entry fields, radio buttons, and pictures.  All
window details share a common set of attributes, most of
which you set through the tool palette or tool box for
each detail object:
q The color of the border of the detail ($bordercolor)
q Whether the detail is calculated ($calculated)
q Whether the detail is display only ($display)
q Whether the detail is enabled ($enabled) and/or
active ($active) whn you open the window (see
Open Window Detail below)

q The drag and drop options ($drag and $drop)
q The floating edge options ($edgefloat)
q The 3D effects options ($effect)

Window Detail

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

Scrolling Detail

Iconic Detail

$horzscroll $vertscroll

$iconid

q The name of the field to which the object corresponds ($fieldname)
q Whether the detail is local ($local)
q The tab order number of the detail ($order)
q The field procedure ($proc)
q The color of the field text, if any ($textcolor)
q The position of the top edge of the object ($top)
(cid:73)(cid:32) $top represents the pixel position at runtime.  The position during design may differ from

this by a pixel.

q Whether the detail is visible ($visible)
(cid:73)(cid:32) The $display attribute is not valid for open windows (see the section below on Open

Window Detail).

Window details come in two basic flavors, scrolling details and iconic details.  Scrolling details are those
objects that have scroll bars; iconic details are those objects that have icons.  Scrolling details (entry/display
fields, list fields of various sorts, and picture fields) can have horizontal and vertical scroll bars ($horzscroll
and $vertscroll).  Iconic details (pushbuttons, button areas,  and check boxes) can have an icon id for
looking up the icon that represents the field in the window ($iconid).

Scrolling Detail

$horzscroll

$vertscroll

Entry Detail

List Detail

Picture Detail

Table

$listheight

$showselected

$noscale

$picture

$autofind
$autotablen
$formatmode
$formatstring
$hasborder
$inputmask

$multiline
$negallowed
$uniqindex
$uppercase
$shownulls
$zeroshownempty

$colheader
$enterable
$extendable
$fixedcolumn
$horzdividers
$rowsection
$tabcbobjs
$tabcheight
$tabclinestyle
$tabcobjs

$tabhbobjs
$tabhheight
$tabhlinestyle
$tabhobjs
$tableheader
$tabrbobjs
$tabrheight
$tabrlinestyle
$tabrobjs
$vertdividers

Scrolling details come in three basic varieties, entry, list, and picture details.
q The entry detail has several attributes that you set through the tool box for entry and display fields and

also for combo boxes, which are entry fields combined with list fields:

q Whether the field is an automatic find field (not relevant for client/server applications, $autofind)
q The autotab length of the field ($autotablength)
q The format string for displaying the field value ($formatstring)
q The type of format string ($formatmode)
q Whether the field has a border ($hasborder)
q The input mask (entry fields only, $inputmask)
q Whether the field has more than one line ($multiline)
q Whether to allow negative values ($negallowed)
q Whether to make the values unique ($uniqindex)
q Whether to force the letters you enter to upper case ($uppercase)
q Whether to show null values as NULL or empty ($shownulls)
q Whether to show zero values as empty ($zeroshownempty)

List details add an attribute containing the number of lines in the list ($listheight) and whether to show the
lines selected in the list using highlighting ($showselected).  Picture details add an attribute containing the
picture ($picture) and one specifying whether to scale the picture with the field ($noscale).

Iconic details include the button and check
box details.  Check box details have no
additional attributes.  Button details have
several attributes corresponding to settings
you make in the tool box for pushbuttons
and button areas:
q Whether the detail is active in enter

data mode ($actedata)

q Whether the detail is active when no

procedures are executing ($actnoproc)

q The kind of button (user-defined,

Cancel, OK, and so on, $buttonmode)

q Whether the detail is inactive when
there is no record in the CRB
($inactnorec)

Iconic Detail

$iconid

Button Detail

Check Box Detail

$actedata
$actenoproc
$buttonmode

$inactnorec
$noflash
$nogray

$actedata
$actenoproc
$buttonmode

$inactnorec
$noflash
$nogray

q Whether the button area flashes or not when you press it ($noflash)
q Whether Omnis grays out the button when it disables it ($nogray)

