Open Tool Group Control

Notation

[$root.]$prefs.$toolbar.TOOLBAR.$groups.GROUPNAME.
$controls.CONTROLNAME.Attribute

Attribute

an open tool group control attribute

An open tool group control is a button or droplist control that belongs to an open tool group. $controls is an
attribute of the tool group and has all the standard attributes together with the following.

$enabled
$iconid
$state
$controltype

$controlpos
$controltext
$controlcallproc
$controllist
$controllistcalc

YES
YES
YES
NO

NO
YES
YES
YES
YES

true if the control is enabled
icon id from the icon data file; buttons only
true if the control is down; buttons only
toolgroup control type: kToolSpacer, kDroplist, kToolCommandButton,
kToolToggleButton, or kToolGroupButton
position of the control within the toolgroup
text associated with the control
procedure associated with the control
name of the list displayed in the droplist control
calculation behind the list for a droplist control

