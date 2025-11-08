Tool Group Control

Notation

[$root.$libs.LIBRARYNAME.]$formats.FORMATNAME.
$toolgroup.$controls.Attribute

Attribute

a tool group control attribute

A tool group control is a button or droplist control that belongs to a tool group. $controls is an attribute of
the tool group and has all the standard attributes together with the following.

Can assign Description

Attribute
$iconid
$controltype

YES
YES

YES
$controltext
YES
$controlcallproc
YES
$controllist
YES
$controllistcalc
$controlinitdisable YES
YES
$controlinittrue

$controlinitchoice YES

$controlwidth

YES

icon id from the icon data file; buttons only
control type: kToolSpacer, kDroplist, kToolCommandButton,
kToolToggleButton, or kToolGroupButton
text associated with the control
procedure associated with the control
name of the list displayed in the droplist control
calculation behind the list for a droplist control
true if the control is initially disabled
true if the control is initially true, that is, pressed for a button or dropped for
a droplist
initial radio button in a group of radio buttons, kToolGroupButton; there is
no error checking for two within the same group
width of the control; droplists only

