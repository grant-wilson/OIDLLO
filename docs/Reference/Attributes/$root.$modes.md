$root.$modes
Notation

[$root.]$modes.Attribute

Attribute

an Omnis modes attribute

The Omnis modes are contained in the $root.$modes group. An Omnis mode is an object that controls the
behavior of the Omnis system. For example, the object $disableenter is used to enable or disable the Enter
and Escape keys during data entry. Many of the Omnis modes take a true or false value and can be set
appropriately to change the mode. Other objects in the $modes group report the current main file, the
current list, and so on.

Attribute
$libopen

$nocanceltest
$disableenter
$nowait
$mainfile
$curlist
$curreport
$cursearch
$autopubs
$autosubs
$receiveaevents

Can assign Description

NO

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

true if Omnis is in the "library open" state, that is, a library is open and the
Design menu is enabled
true if Disable cancel test at loops is enabled
true if Disable Enter and Escape keys is enabled
true if Do not wait for semaphores is enabled
name of the main file
name of the current list
name of the current report format
name of the current search format
true if Enable automatic publications is enabled
true if Enable automatic subscriptions is enabled
true if Enable receipt of Apple events is enabled

$ccursor

YES

current mouse cursor. It takes one of the following constants: kcursArrow,
kcursWatch, kcursIbeam, kcursCross, kcursHelp, kcursNogo, kcursDrag,
kcursCopy, kcursMcopy, kcursVsplitter, kcursHsplitter, kcursOther, or
kcursExamine
true if automatic changes to the cursor are disabled
returns the width of the Omnis window drawing area in pixels
returns the height of the Omnis window drawing area in pixels

$fixedcursor
$width
$height
For Windows 3.x, $height and $width return the dimensions of the Omnis window without the title and
menu bar. For the Macintosh, they return the dimensions of the main screen under the menu bar.

YES
NO
NO

