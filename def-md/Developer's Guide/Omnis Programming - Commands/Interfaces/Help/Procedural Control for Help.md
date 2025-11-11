Procedural Control for Help
You can use dot notation in your procedure commands to turn the help bar on or off and to control its font
and font size. The following examples illustrate how you can set them.

Calculate $root.$prefs.$helpbaron as kTrue

; turns the help bar on

Calculate $root.$prefs.$helpbaron as kFalse

; turns it off

On the Macintosh,

; This procedure is for Mac only

; The Help balloons can only be turned on via

; the Macintosh System 7 menu

If $root.$prefs.$balloonson = kTrue

; tests for balloons on

; note that $balloonson is a read-only attribute

; do something

End If

; ...

If $root.$prefs.$balloonson = kFalse

; tests for balloons off

; do something else

End If

The attribute $helpfont takes a parameter in the form of 'FontName;FontSize'.  This parameter is optional
and the font defaults to Helvetica (in Windows) or Geneva (on the Macintosh).
(cid:73)(cid:32) This parameter is a string literal, so you must quote it.  Also note the semicolon that

separates to the two components of this parameter.  The font applies to both the help bar
and the help balloons on the Macintosh.

Calculate $root.$prefs.$helpfont as 'Helv;10'

; Sets the text font and size in the Help Bar

Calculate $root.$prefs.$helpfont as 'Geneva;14'

; e.g. Geneva 14 pt for the Macintosh

