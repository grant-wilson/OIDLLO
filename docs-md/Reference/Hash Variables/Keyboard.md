Keyboard

#ALT
#KEY
#SHIFT
#CANCEL
#KEYPRESS
#SKEY
#COMMAND
#OK
#STAB
#CTRL
#OPTION
#TAB
#ENTER
#RETURN

(cid:73)(cid:32) You can detect when certain keys are pressed by testing these hash variables. Keyboard
events such as #CTRL, #OPTION, #SHIFT, and so on, are reported to a field procedure
and control procedure(s) during data entry. However, the #KEYPRESS, #KEY and
#SKEY events are only reported when the $keyevents library preference is enabled; they
are normally turned off for better performance.
The Macintosh keys #OPTION and #COMMAND are equivalent to #ALT and #CTRL,
respectively.

#ALT

True if the Alt (or Option on the Macintosh) key is held down. In the Windows
environment, the Alt key has a special function, and Omnis systems should not make
use of this key except as the usual keyboard alternatives for pushbuttons and menus.
Note that #ALT and #OPTION are equivalent.

#CANCEL

True if the user has pressed Escape (or Cmnd-period on the Macintosh), or clicked on
a Cancel pushbutton to terminate enter data. It is sent together with #AFTER.

#COMMAND

True if the Cmnd key (or Ctrl key under Windows) is held down. Note that
#COMMAND and #CTRL are equivalent.

#CTRL

True if the Ctrl key (or Cmnd on the Macintosh) is held down. Note the Macintosh
extended keyboard has a special Ctrl key but this key is not detected by Omnis. #CTRL
and #COMMAND are equivalent.

#ENTER

True if the Enter key is pressed when a #OK event is reported to a control procedure.

#KEY

A single character string variable that holds the value of the most recently pressed,
printable key (that is, all keys except the non-printable "special" modifier keys such as
Home, Backspace, End, and so on). It is reported only when lib.$prefs.$keyevents is
true. See #SKEY.

#KEYPRESS

True if the keyboard has been used. It is reported only when lib.$prefs.$keyevents is set
to true.

#OK

#OPTION

#RETURN

True if the Return key is pressed or OK button is clicked to terminate enter data. It is
nearly always sent together with #AFTER.

True if the Option (or Alt under Windows) key is held down. Note that #OPTION and
#ALT are equivalent.

True if a #OK event is reported to a control procedure and enter data was terminated
by pressing the Return key.
Example
; Control procedure example
If #OK & #RETURN

OK message {Enter data was terminated by the Return key}

End If

(cid:73)(cid:32) When editing a multi-line text field, pressing the Return key starts a new line; pressing

Enter or Shift-Return triggers an OK.

#SHIFT

True if the Shift key is held down.

#SKEY

Variable that holds one of a set of predefined numeric constants, depending on the last
"special" or non-printable key pressed (such as Home, Up arrow, and so on). It is
reported only when lib.$prefs.$keyevents is true.

The constants are as follows:

kFwdDel
kClear
kInsert
kUp
kDown
kLeft
kRight
kPUp
kPDown
kPLeft
kPRight
kHome
kEnd
kBack

Forward Delete key
Clear key
Insert key
Arrow up key
Arrow down key
Arrow left key
Arrow Right key
Page up key
Page down key
Page left key
Page right key
Home key
End key
Backspace key

#STAB

#TAB

True if the user has pressed Shift-Tab, moving the cursor to the previous field. It is
nearly always sent together with #AFTER.

True if the user has pressed Tab moving to the next field. It is nearly always sent
together with #AFTER.

