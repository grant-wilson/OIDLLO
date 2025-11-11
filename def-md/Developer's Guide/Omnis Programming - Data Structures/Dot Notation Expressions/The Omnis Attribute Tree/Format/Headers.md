(cid:73)(cid:32) The dot notation actually represents all format types within a single type internally, though

the validity of the attributes depends on the actual type of format object you are dealing
with in the expression.  The type breakdown is solely for the purpose of clarifying the
attribute structure.

Headers

A header is a structure that contains information about an object.

There are three types of format header object:  file format headers, window headers, and report headers.
Each header contains information about the format.  The data header contains some extra information for
file formats relating to the data file and CRB slot associated with the file format if you are using data files.

(cid:112)(cid:32) You can think of header types as continuations of the attributes for the three format
objects; there is a one-to-one relationship between the format headers and the format
objects.

These types actually share nothing in common and are quite distinct in the attribute tree.

The window header extends the window type with the various
window attributes that you can set through the Window
attributes dialog (Modify>>Window Attributes):
q The title of the window ($title) and whether to show it
($showtitle), which is meaningful only for palette and
dialog windows, which have the option of not having a title
q The bounding box of the window ($top, $left, $height, and

$width, all in pixels)

q The style of window ($style)
q The boxes the window possesses ($closebox, $growbox,

$zoombox, $minimizebox)

Window Header

$aligntogrid
$backcolor
$backpattern
$bringinfront
$clickbehind
$closebox
$defaultsizes
$enablemenu
$growbox
$height

$horzgrid
$horzscroll
$keepclicks
$left
$minimizebox
$modelessdata
$proc
$showgrid
$sizetogrid
$showcommands

$showtitle
$startfield
$style
$title
$top
$vertgrid
$vertscroll
$width
$zoombox

q The scroll bars ($horzscroll, $vertscroll)
q The various check box options ($showcommands, $clickbehind, $keepclicks, $enablemenu,

$bringinfront, and $modelessdata)

There are two attributes set through the tool palette, $backcolor and $backpattern, the background color and
pattern for the window.

The next set of attributes are the items from the Arrange menu:
q Show the grid ($showgrid)
q Align or size to the grid ($aligntogrid, $sizetogrid)

q Grid size ($horzgrid, $vertgrid, $defaultsizes)

The last attribute, $startfield, contains the number of the first enterable field on the window.  This lets you
force that particular field to be the first field the cursor enters in the window without having to reorder all
the fields.

The report header  extends the report format object with the various
report attributes that you can set through the Parameters dialog
(Modify>>Parameters):
q Margins ($topmargin, $leftmargin, $bottommargin)
q Record spacing ($recordspacing)
q Repeat factor ($repeatfactor)
q Print horizontal pages ($horzpages)
q Label report options ($islabel, $labelcount, $labelwidth)
q Export format report ($isexport, $exportformat)

Report Header

$aligntogrid
$bottommargin
$exportformat
$horzgrid
$horzpages
$isexport
$islabel
$islist
$labelcount
$labelwidth
$leftmargin

$mainfile
$mainlist
$recordspacing
$repeatfactor
$showgrid
$showprinterpagesize
$sizetogrid
$sorts
$topmargin
$vertgrid

The $islist attribute comes from the check box on the Sort fields
dialog (Modify>>Sort Fields) that specifies that the report comes
from a list instead of from the current report buffer or the CRB.  The $sorts group contains any sort fields
you’ve defined through the Sort fields dialog.  The $mainfile and $mainlist attributes show the data file or
list the report uses.

The next set of attributes are the items from the Arrange menu:
q Show the grid ($showgrid)
q Align or size to the grid ($aligntogrid, $sizetogrid)
q Grid size ($horzgrid, $vertgrid)
q Whether to make the design window show the printer page width after taking margins into account

($showprinterpagesize); from the Arrange menu for reports only

The file format header  extends the file format object with three
attributes set through the Modify menu (not relevant for client/server
applications):
q The initial file mode in which to open the data file ($filemode) (set

through the Modify>>Set File Mode menu item)

q The group of open indexes ($indexes) (set through the indexing of

fields in the file format design window)

File Format Header

$filemode
$indexes
$conns

q The group of connected files ($conns) (set through the Modify>>Set Connections menu item)

The file format data header contains some attributes relating to
the current values associated with an open data file (not relevant
for client/server applications):
q The current file mode ($filemode)
q The default data file ($ddata)
q The CRB slot for the file format ($slot)

File Format Data Header

$filemode
$ddata
$slot

