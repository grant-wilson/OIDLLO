Redraw named fields

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

First field name Final field name
¤ All windows

Syntax:

Redraw named fields first-field-name to final-field-name

[(All windows)]

This command redraws a range of named fields. The range of fields is specified by entering the first and
final field names from the Field names window. The ordering of fields is defined by the Field names
window, that is, the order in which the file formats and fields are listed. All field types can be redrawn.
Omnis also redraws any fields which are local to the redrawn fields. Hash variables are treated the same as
fields in files. In this case, the ordering of the fields is: #S1..#S5,#L1..#L8, #1..#60, so that Redraw #S3 to
#2 will redraw #S3, #S4, #S5,  #L1..#L8, #1 and #2.

For normal fields, this command gets its data from the CRB. Changes made to field values in the CRB are
not shown on the window until the fields are redrawn. (See Redraw lists).

The command can be executed for fields either in the top window or in all open windows. The command
does nothing if there are no open windows.
; Redraw #S1 to #2
Redraw named fields #S1 to #2

