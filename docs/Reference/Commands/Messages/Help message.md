Help message

Platform:
Parameters:

All

Reversible:

NO
Help message (text)
¤ Disabled only
¤ Checked only

Flag affected:

NO

Syntax:

Help message [([Disabled only][,Checked only])] {message}

This command specifies the help message to be displayed by the current help system. The Help system(s)
available will depend on the operating system(s) available to Omnis. Normally, the Help status bar is always
available for all platforms. See the Omnis Developer's Guide for more information about Help.

Multiple help messages can be added to a procedure but they should always be the first commands in the
procedure, whether it be a procedure behind a window field or menu option. Different messages can be
specified for the Disabled only and Checked only state for a menu line. (The active and disabled state
apply to window fields as well as menu lines.)

; Procedure for Menu Line 1   ;; comments do not count
Help message {This is the active menu help message}
Help message (Disabled only) {This is the disabled menu's help message}
Help message (Checked only) {This is the checked menu's help message}
Help message (Disabled only, Checked only) {This is the disabled and
checked menu's help message}
; menu procedure proper starts after help messages
Open window WCALLS
; and so on.

The help messages for the Omnis built-in menus and design windows are read from a data file called
O7HELP.DF1 in Windows or Omnis help data on the Macintosh.

For your own menus and windows, the lookup() function can be used to obtain help messages from a data
file. For example
Calculate IndexValue as sys(85)  ;; sys(85) returns procedure name
Help message {[lookup(Help,IndexValue)]}

Help Balloons for Macintosh
When System 7 is running on the Macintosh, your help messages can be displayed in the help balloons.
They must first be turned on using the Help menu. Messages are displayed when the cursor is placed over
the menu options or fields. The library preference $balloonson is true when the Macintosh help balloons are
available.

See Open lookup file, and the sys(85) and lookup() functions in chapter 1 of this manual.

