Send to a window field

Platform:
Parameters:

All

YES

Reversible:
¤ Page for screen
Field name or number

Flag affected:

NO

Syntax:

Send to a window field [(Page for screen)] {field-name|number}

This command directs a report output to the specified window field on the top window. The field is changed
into a standard screen report window and has all the features of the standard screen report window. The
field cannot be used as a "normal" field until the window is reopened. The Print popup menu (a Bold P in
the top-right corner) is installed in the usual way. See the Send to screen command.

The original field value is not altered by the report, the effect is purely visual. You can use a sizeable
window with a field which has floating right and bottom edges to create a report which the user can size
and move.

An error is generated if the field name or number is invalid for the current window.

The Page for screen option can be selected; this paginates the report as pages which are the height of the
field.
Open window WSHOWREPORT
Send to a window field {#S1}
Print report

