Redraw windows

All

Platform:
Parameters:
Syntax:

Reversible:
¤ All windows

NO

Redraw windows [(All windows)]

Flag affected:

NO

This command redraws the top window so that the contents of the CRB are displayed correctly. Omnis
redraws all the fields either in the top window or in all the open windows if the All windows option is
chosen. If there are no open windows, the command does nothing.

As Omnis rarely redraws a window, you must use the Redraw commands to display the changes made to a
record, for example, by issuing a Redraw windows command immediately before an Enter data command to
reflect initial values.

Fields are redrawn automatically as the cursor enters each field.
Open window W_INVOICES
Call procedure 20 {Calculate initial values}
Redraw windows
Enter data

See Redraw named fields, Redraw numbered fields, Calculate.

