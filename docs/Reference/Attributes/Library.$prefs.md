Library.$prefs
Notation

[$root.]LIBRARYNAME.$prefs.Attribute

Attribute

a library preference attribute

The following attributes are all attributes of LIBRARYNAME.$prefs, the library preference objects. A
library preference is an object that controls the behavior of an Omnis library; each library has its own set of
preferences. For example, $dateformats is the group containing the date format table for the library. Many
of the library preferences take a true or false value that you can set to enable or disable the option.

Omnis will not generate the events associated with $keyevents, $rmouseevents, $mouseevents, and
$statusevents unless you set the library preference to true. On windows with more than 10 fields, for
example, turning on $statusevents can cause performance problems.

Can assign Description

Attribute
YES
$exportedquotes
$sharedpictures
YES
$uniquefieldnames YES
$mixedfieldnames YES
$sensitivefieldnames NO

$sensitivefilenames YES
NO
$windowfonts

true if Enclose exported text in quotes option is enabled
true if Shared picture format option is enabled
true if Unique field names option is enabled
true if Mixed case field names option is enabled
true if Case sensitive field names option is enabled (you can assign values to
this attribute if $mixedfieldnames is turned on)
true if Case sensitive file names option is enabled
group for the window font table; the font name of each member in this group
is represented by $fontname

$reportfonts

$colors

$dateformats
$keyevents
$mouseevents

$rmouseevents
$statusevents

$radiobuttonsize
$checkboxsize
$autoscroll

$visondonotgray
$colormap
$colorlookup
$v2combos
$canfocus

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

YES
NO
NO
YES
YES

$sqlstripspaces
YES
$screencoordinates YES

group for the report font table; $fontname represents the font name of each
member in this group
group for the color table; $rgb represents the rgb value of each group
member
group for the date format table
option to activate #KEYPRESS, #KEY, and #SKEY events
option to activate mouse events #MOUSEENTER, #MOUSELEAVE,
#MOUSEUP, #MOUSEDOWN, and #HOLD
option to activate right mouse events #RMOUSEUP, and #RMOUSEDOWN
option to activate #SHOWN, #HIDDEN, #ENABLED, and #DISABLED
events
size of the circular radio button graphic
size of the square check box graphic
true if the scroll thumb updates the window while scrolling on the Windows
platform
keeps disabled buttons visible when do not gray attribute is set
group representing the format #COLORMAP
lookup value into the current palette
true if combo boxes and dropdown lists have Omnis 7 version 2 behavior
determines whether buttons, check boxes, radio buttons get the focus on an
open user-defined window; it must be set before the window is opened to
have any effect. It takes the values kPlatformdefault, kNofocus, kFocus
true if trailing spaces are stripped from retrieved character columns
true if by $hscale and $vscale scale the open windows

$hscale
$vscale
$fontscale

YES
YES
YES

horizontal scale factor of window when $screencoordinates is set
vertical scale factor of window when $screencoordinates is set
true if font scaling occurs when $screencoordinates is true

