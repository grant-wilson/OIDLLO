Set reference

Platform:
Parameters:

All

Reversible:

NO
Variable name (of type Item reference)
Notation for an item (can be a calculation)

Flag affected:

NO

Syntax:

Set reference variable-name to notation

This command sets up and stores a reference to an item in a reference variable. It assigns an "alias" for an
item of notation which you do not want to type each time the item is referenced in the code. The variable is
a local, format, or library variable of type "Item reference."

For example, in the initialization procedure for a window, the notation for a field on the window is stored in
the reference variable FREF by including the following:
Format variable FREF (Item reference)
Set reference FREF to $cwind.$objs.TOTAL
; now set the color of the TOTAL field
Calculate FREF.$forecolor as 6

See also Format variable.

