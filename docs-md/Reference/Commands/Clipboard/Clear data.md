Clear data

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Field name
¤ Redraw field
¤ All windows

Syntax:

Clear data [field-name] [([Redraw field][,All windows])]

This command clears the data from the specified field or current selection. The data is lost and is not placed
on the clipboard. In the case of a null selection when the cursor is merely flashing in a field and no
characters are selected, the Clear data command will literally clear "nothing".
; clears the current selection in the current field
; and redraws the field
Clear data (Redraw field)

