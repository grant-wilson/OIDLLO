Copy to clipboard

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Field name

Copy to clipboard [field-name]

This command copies the contents of the specified field or current selection and places it on the clipboard.
In the case of a null selection when the cursor is merely flashing in a field and no characters are selected,
the Copy to clipboard command will literally copy "nothing".
; copies one field to another and then
; clears the first field
Copy to clipboard C_NAME
Paste from clipboard C_COMPANY (Redraw field)
Clear data C_NAME (Redraw field)

