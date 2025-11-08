Open Tool Group

Notation

[$root.]$prefs.$toolbar.TOOLBAR.$groups.Attribute

Attribute

an open toolgroup attribute

An open tool group is a group of tool bar controls (buttons, droplists, and so on) currently displayed in a
tool bar or floating tool palette. $groups is an attribute of the tool bar and has all the standard attributes
together with the following.

Attribute
$name
$visible
$allowdrag
$controls
$isfloating
$toolowner

Can assign Description

NO
YES
YES
NO
NO
NO

name of the tool group; this becomes the title of the floating tool palette
true if the tool group is visible
true if the tool group can be dragged
group of tool group controls; spacers, buttons, etc.
true if the toolgroup is floating, that is, it is currently a tearoff window
toolbar the toolgroup belongs to: kTopToolbar, kBottomToolbar,
kLeftToolbar, or kRightToolbar

