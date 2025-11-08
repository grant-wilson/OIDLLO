Paste from clipboard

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

Paste from clipboard [field-name] [([Redraw field][,All windows])]

This command pastes the contents of the clipboard into the specified field, current selection or at the
insertion point. When the field name parameter is specified, the Paste from clipboard command pastes the
contents of the clipboard into the field replacing the contents of the whole field. However, when the field
name parameter is not specified the command will paste the contents of the clipboard at the current
selection (a range of selected characters) or the insertion point within the current field.
; copies one field to another and then
; clears the first field
Copy to clipboard C_NAME
Paste from clipboard C_COMPANY (Redraw field)
Clear data C_NAME (Redraw field)

