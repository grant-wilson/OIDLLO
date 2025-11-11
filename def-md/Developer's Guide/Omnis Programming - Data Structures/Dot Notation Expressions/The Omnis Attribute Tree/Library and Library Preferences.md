(cid:73)(cid:32) The $insertlist method is a very fast way to build a list from a group of items.  For

example, if you want to display a list of file formats, you can build a list from the group of
file formats ($files) in the library object with a single, very fast Calculate command.

Library and Library Preferences
Omnis libraries have attributes relating to the file containing the library and
the set of objects the library contains.
q Whether the library is open in shared mode ($shared) or is locked

($locked)

(cid:112)(cid:32) You can optimize performance of your multiple-library

application by turning off $shared for libraries you don’t
need to open in shared mode.

q Whether the library is an extension library ($extension), a library that

Omnis opened automatically when you started Omnis and which is in the
Omnis Extensions folder or EXTERNAL directory

Library

$controlproc
$disksize
$extension
$files
$formats
$freesize
$ignoreexternal
$libvardefs
$libvars

$locked
$menus
$pathname
$prefs
$reports
$searches
$shared
$userlevel
$windows

q Path name of the file ($pathname), disk size of file ($disksize), and free space in file ($freesize)
q Current security level of the library ($userlevel)
q Library control procedure ($controlproc)
q Whether to ignore external mode ($ignoreExternal); setting this to True lets you access any format in

an external library regardless of the setting of its external attribute

q Groups of library variables ($libvars and $libvardefs), file formats ($files), windows ($windows),

reports ($reports), menus ($windows), searches ($searches), and all objects the library owns ($formats)

q Group of library preferences ($prefs, see Library Preferences object below)

Library preferences are the set of preferences that apply to each
library separately.  The first set of attributes refers to options you
can set with the File>>Omnis Preferences>>Options menu item:
q Whether to export strings in quotes ($exportedquotes)
q Whether to store pictures in shared picture format

($sharedpictures)

q Whether field names must be unique ($uniquefieldnames)
q Whether field names are mixed or upper case

($mixedfieldnames)

q Whether field or file format names are case sensitive

($sensitivefieldnames, $sensitivefilenames)

There are several attributes containing the several tables each
library maintains for things such as fonts and colors:
q The window font table ($windowfonts)
q The report font table ($reportfonts)

Library Preferences

$autoscroll
$booleanformats
$canfocusbuttons
$checkboxsize
$colormap
$colors
$colorlookup
$dateformats
$exportedquotes
$fontscale
$hscale
$inputmasks
$keyevents
$mixedfieldnames
$mouseevents
$numberformats

$radiobuttonsize
$reportfonts
$rmouseevents
$screencoordinates
$sensitivefieldnames
$sensitivefilenames
$sharedpictures
$sqlstripspaces
$statusevents
$textformats
$uniquefieldnames
$v2combos
$visondonotgray
$vscale
$windowfonts

q The color table ($colors) and color map ($colormap)
q The date format table ($dateformats)
q The number formats table ($numberformats)
q The Boolean formats table ($booleanformats)
q The text formats table ($textformats)
q The input masks table ($inputmasks)

There are several option settings controlling object behavior in the library that you can set only through the
notation.
q Whether to recognize #KEYPRESS, #KEY, and #SKEY events in procedures ($keyevents)
q Whether to recognize #MOUSEENTER, #MOUSELEAVE, #MOUSEUP, #MOUSEDOWN,  and

#HOLD events in procedures ($mouseevents)

q Whether to recognize #SHOW, #HIDDEN, #ENABLED, and #DISABLED events in procedures

($statusevents)

The second set lets you set specific appearance attributes for different user interface elements throughout the
library:
q Radio button icon size in pixels (one side of the square)  ($radiobuttonsize)
(cid:73)(cid:32) This attribute does not apply to three-dimensional radio buttons.

q Check box icon size in pixels (one side of the square) ($checkboxsize)
(cid:73)(cid:32) This attribute does not apply to three-dimensional check boxes.
q Lookup value into the current color palette ($colorlookup)
q Windows scaling ($screencoordinates, $hscale, $vscale, and $fontscale)
(cid:73)(cid:32) This latter group of attributes handles scaling for different monitor sizes.  If

$screencoordinates is true, Omnis scales the windows in the library to the monitor size in
$hscale and $vscale, the horizontal and vertical size of the monitor in pixels (640x480, for
example).  $fontscale is true if you want to scale fonts as well.  You set these through the
user interface with the two check boxes Use screen coordinates and Scale fonts, which
you set through the File>>Omnis Preferences>>Options menu item.

The last set lets you control the behavior of certain UI elements:
q Automatic updating of the window while scrolling (Windows only) ($autoscroll)
q Disabled buttons still visible when do not gray attribute set ($visondonotgray)
q Whether combo boxes have version 2 behavior or version 3 behavior ($v2combos, see the section on

Lists in Building Windows)

q Whether buttons get the focus on an open, user-defined window ($canfocusbuttons)
q Whether to strip trailing spaces from SQL character data ($sqlstripspaces)

